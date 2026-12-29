#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate real neural-voice MP3s and word-level timing manifests for all StratSix tutorials.

Extracts all tutorials from index.html (both the 12 core TOEFL task tutorials and the 24
grammar tutorials), synthesizes each narration and example dialogue line using Microsoft
Neural voices (edge-tts), concatenates each tutorial into a single compact MP3
(audio/tutorials/<id>.mp3), and writes its word-level timing manifest
(audio/tutorials/<id>.js).

Usage:
    python3 tools/tutorials/gen_audio.py                 # generate all 36 tutorials
    python3 tools/tutorials/gen_audio.py --only r-cw,l-conv
"""

import argparse
import asyncio
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parents[2]
INDEX_HTML = ROOT / "index.html"
OUT_DIR = ROOT / "audio" / "tutorials"
CACHE_DIR = Path(tempfile.gettempdir()) / "stratsix_tts_cache"

VOICES = {
    "N": ["en-US-AvaMultilingualNeural", "en-US-JennyNeural", "en-US-AriaNeural"],
    "W": ["en-US-EmmaMultilingualNeural", "en-US-AriaNeural", "en-US-JennyNeural"],
    "M": ["en-US-BrianMultilingualNeural", "en-US-ChristopherNeural", "en-US-GuyNeural"],
}

SPEAKER_NAMES = {
    "N": "Coach Maya",
    "W": "Speaker",
    "M": "Prof. David",
}

LINE_GAP = 0.35
SEG_GAP = 0.45

NODE_EXTRACT = r"""
const fs = require('fs');
const vm = require('vm');
const html = fs.readFileSync(process.argv[1], 'utf8');
const lines = html.split('\n');
const stub = `
var window = globalThis;
var BS = {
  sections: {
    reading: { days: Array.from({length:25}, (_,i)=>({n:i+1, stages:[]})) },
    listening: { days: Array.from({length:25}, (_,i)=>({n:i+1, stages:[]})) },
    writing: { days: Array.from({length:25}, (_,i)=>({n:i+1, stages:[]})) },
    writing2: { days: Array.from({length:25}, (_,i)=>({n:i+1, stages:[]})) },
    speaking: { days: Array.from({length:25}, (_,i)=>({n:i+1, stages:[]})) }
  },
  tutorials: {}
};
`;
const coreStart = lines.findIndex(l => l.trim().startsWith('BS.tutorials = {};'));
let coreEnd = coreStart + 360;
for (let i = coreStart + 250; i < Math.min(lines.length, coreStart + 600); i++) {
  if (/^BS\.scoredSpeakingDays\s*=/.test(lines[i])) { coreEnd = i; break; }
}
const coreCode = lines.slice(coreStart, coreEnd).join('\n');
const gtStart = lines.findIndex(l => l.includes('/*GT_PATCH_START*/'));
const gtEnd = lines.findIndex(l => l.includes('/*GT_PATCH_END*/'));
const gtCode = lines.slice(gtStart, gtEnd + 1).join('\n');

const ctx = { console };
vm.createContext(ctx);
vm.runInContext(stub + '\n' + coreCode + '\n' + gtCode + '\nthis.TUTS = BS.tutorials;', ctx);

const out = Object.values(ctx.TUTS).map(t => ({
  id: t.id,
  sec: t.sec,
  task: t.task,
  ch: t.ch.map((c, ci) => ({
    name: c.name,
    segs: c.segs.map((s, si) => ({
      ci, si,
      lines: (s.play || []).concat(['N: ' + s.say]).map(raw => {
        const m = /^([A-Z]{1,2}):\s*([\s\S]*)$/.exec(raw);
        const role = m ? m[1][0] : 'N';
        const txt = (m ? m[2] : raw).trim();
        return { role: (role === 'W' || role === 'M') ? role : 'N', text: txt };
      })
    }))
  }))
}));
process.stdout.write(JSON.stringify(out));
"""


def extract_tutorials():
    proc = subprocess.run(
        ["node", "-e", NODE_EXTRACT, str(INDEX_HTML)],
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(proc.stdout)


def clean_speech_text(text: str) -> str:
    t = re.sub(r"<[^>]+>", "", text)
    t = t.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    t = t.replace("\u2026", ", ").replace("...", ", ")
    t = re.sub(r"\bTOEFL\s+iBT\b", "Toe-ful I B T", t, flags=re.I)
    t = re.sub(r"\bTOEFL\b", "Toe-ful", t, flags=re.I)
    t = re.sub(r"\biBT\b", "I B T", t, flags=re.I)
    t = re.sub(r"\s+", " ", t).strip()
    return t


def cache_key(role: str, text: str) -> str:
    h = hashlib.sha1(f"v1|{role}|{text}".encode("utf-8")).hexdigest()[:16]
    return f"{role}_{h}"


def probe_duration(path: Path) -> float:
    proc = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    return float(proc.stdout.strip())


def ensure_silence(seconds: float) -> Path:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    ms = int(round(seconds * 1000))
    p = CACHE_DIR / f"sil_{ms}ms.mp3"
    if not p.exists():
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-f",
                "lavfi",
                "-i",
                "anullsrc=r=24000:cl=mono",
                "-t",
                f"{seconds:.3f}",
                "-c:a",
                "libmp3lame",
                "-b:a",
                "48k",
                str(p),
            ],
            check=True,
        )
    return p


async def synth_line(sem: asyncio.Semaphore, role: str, text: str):
    cleaned = clean_speech_text(text)
    key = cache_key(role, cleaned)
    mp3_path = CACHE_DIR / f"{key}.mp3"
    meta_path = CACHE_DIR / f"{key}.json"

    if mp3_path.exists() and meta_path.exists() and mp3_path.stat().st_size > 200:
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        return mp3_path, meta

    voices = VOICES.get(role, VOICES["N"])
    last_err = None
    async with sem:
        for attempt in range(4):
            voice = voices[min(attempt, len(voices) - 1)]
            try:
                comm = edge_tts.Communicate(cleaned, voice, rate="+0%", boundary="WordBoundary")
                buf = bytearray()
                words = []
                async for chunk in comm.stream():
                    if chunk["type"] == "audio":
                        buf.extend(chunk["data"])
                    elif chunk["type"] == "WordBoundary":
                        words.append([
                            chunk["text"],
                            round(chunk["offset"] / 1e7, 3),
                            round(chunk["duration"] / 1e7, 3),
                        ])
                if len(buf) > 200:
                    CACHE_DIR.mkdir(parents=True, exist_ok=True)
                    mp3_path.write_bytes(bytes(buf))
                    dur = round(probe_duration(mp3_path), 3)
                    meta = {"voice": voice, "dur": dur, "words": words}
                    meta_path.write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
                    return mp3_path, meta
            except Exception as e:
                last_err = e
                await asyncio.sleep(0.8 * (attempt + 1))
    raise RuntimeError(f"Failed TTS for [{role}] {cleaned[:60]!r}: {last_err}")


async def build_tutorial(sem: asyncio.Semaphore, tut: dict, force: bool = False):
    tid = tut["id"]
    out_mp3 = OUT_DIR / f"{tid}.mp3"
    out_js = OUT_DIR / f"{tid}.js"

    if not force and out_mp3.exists() and out_js.exists() and out_mp3.stat().st_size > 2000:
        print(f"[skip] {tid} (already generated)", flush=True)
        return

    # Flatten all segments and lines
    flat_segs = []
    tasks = []
    for ch in tut["ch"]:
        for seg in ch["segs"]:
            seg_items = []
            for ln in seg["lines"]:
                idx = len(tasks)
                tasks.append(synth_line(sem, ln["role"], ln["text"]))
                seg_items.append((ln["role"], ln["text"], idx))
            flat_segs.append(seg_items)

    results = await asyncio.gather(*tasks)

    sil_line = ensure_silence(LINE_GAP)
    sil_seg = ensure_silence(SEG_GAP)
    sil_line_dur = probe_duration(sil_line)
    sil_seg_dur = probe_duration(sil_seg)

    concat_files = []
    segs_manifest = []
    cursor = 0.0
    voices_used = set()

    for s_idx, seg_items in enumerate(flat_segs):
        line_entries = []
        for l_idx, (role, orig_text, res_idx) in enumerate(seg_items):
            mp3_path, meta = results[res_idx]
            voices_used.add(meta["voice"])
            start = round(cursor, 3)
            dur = meta["dur"]
            end = round(cursor + dur, 3)
            line_entries.append({
                "r": role,
                "s": start,
                "e": end,
                "t": orig_text,
                "w": meta["words"],
            })
            concat_files.append(mp3_path)
            cursor += dur

            if l_idx < len(seg_items) - 1:
                concat_files.append(sil_line)
                cursor += sil_line_dur

        segs_manifest.append(line_entries)
        if s_idx < len(flat_segs) - 1:
            concat_files.append(sil_seg)
            cursor += sil_seg_dur

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    list_file = CACHE_DIR / f"concat_{tid}.txt"
    list_file.write_text(
        "\n".join(f"file '{p.as_posix()}'" for p in concat_files) + "\n",
        encoding="utf-8",
    )

    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(list_file),
            "-c:a",
            "libmp3lame",
            "-b:a",
            "32k",
            "-ar",
            "24000",
            "-ac",
            "1",
            str(out_mp3),
        ],
        check=True,
    )

    actual_dur = round(probe_duration(out_mp3), 3)
    manifest = {
        "v": 1,
        "id": tid,
        "dur": actual_dur,
        "voices": sorted(voices_used),
        "segs": segs_manifest,
    }
    js_payload = (
        f'(window.__TU_AUDIO=window.__TU_AUDIO||{{}})[{json.dumps(tid)}]='
        f'{json.dumps(manifest, ensure_ascii=False, separators=(",", ":"))};\n'
    )
    out_js.write_text(js_payload, encoding="utf-8")
    kb = out_mp3.stat().st_size / 1024
    jkb = out_js.stat().st_size / 1024
    print(
        f"[ok] {tid:10s} | {len(flat_segs):2d} segs | {len(tasks):2d} lines | {actual_dur:6.1f}s | {kb:6.1f} KB mp3 + {jkb:4.1f} KB js",
        flush=True,
    )


async def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", help="Comma-separated tutorial IDs to generate")
    parser.add_argument("--force", action="store_true", help="Regenerate even if output exists")
    parser.add_argument("--concurrency", type=int, default=6, help="Max concurrent edge-tts streams")
    args = parser.parse_args()

    tuts = extract_tutorials()
    if args.only:
        want = {x.strip() for x in args.only.split(",") if x.strip()}
        tuts = [t for t in tuts if t["id"] in want]
        if not tuts:
            sys.exit(f"No tutorials matched --only={args.only}")

    print(f"Generating neural audio for {len(tuts)} tutorials (concurrency={args.concurrency})...", flush=True)
    sem = asyncio.Semaphore(args.concurrency)
    for t in tuts:
        await build_tutorial(sem, t, force=args.force)
    print("DONE!", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
