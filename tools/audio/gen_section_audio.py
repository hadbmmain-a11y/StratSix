#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate real neural-voice MP3 day bundles for StratSix Speaking and Listening sections.

Extracts all audio clips from BS.sections.speaking and BS.sections.listening (days 1-17)
by evaluating index.html in headless Chrome (ensuring all patches are applied), synthesizes
each line with natural Microsoft Neural voices via edge-tts, concatenates each day into a
compact MP3 sprite (audio/<sec>/d<nn>.mp3), and writes its clip-offset manifest
(audio/<sec>/d<nn>.js).

Usage:
    python3 tools/audio/gen_section_audio.py --section speaking --days 1-17
    python3 tools/audio/gen_section_audio.py --section listening --days 1-17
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
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[2]
AUDIO_ROOT = ROOT / "audio"
CACHE_DIR = Path(tempfile.gettempdir()) / "stratsix_sec_tts_cache"

VOICE_POOLS = {
    "N": [
        "en-US-AvaMultilingualNeural",
        "en-US-BrianMultilingualNeural",
        "en-US-EmmaMultilingualNeural",
        "en-US-AndrewMultilingualNeural",
    ],
    "W": [
        "en-US-EmmaMultilingualNeural",
        "en-US-AvaMultilingualNeural",
        "en-US-AriaNeural",
        "en-US-JennyNeural",
    ],
    "M": [
        "en-US-BrianMultilingualNeural",
        "en-US-AndrewMultilingualNeural",
        "en-US-ChristopherNeural",
        "en-US-GuyNeural",
    ],
}

FALLBACK_VOICES = {
    "N": ["en-US-JennyNeural", "en-US-AriaNeural"],
    "W": ["en-US-JennyNeural", "en-US-AriaNeural"],
    "M": ["en-US-GuyNeural", "en-US-ChristopherNeural"],
}

LINE_GAP = 0.35
CLIP_GAP = 0.45

JS_EXTRACT = r"""() => {
  function clipHash(lines) {
    const norm = lines.map(l => String(l).replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim()).join('\n');
    let h1 = 0x811c9dc5, h2 = 0x01000193;
    for (let i = 0; i < norm.length; i++) {
      const c = norm.charCodeAt(i);
      h1 = Math.imul(h1 ^ c, 0x01000193) >>> 0;
      h2 = Math.imul(h2 ^ (c + i), 0x01000193) >>> 0;
    }
    return h1.toString(36).padStart(7, '0') + h2.toString(36).padStart(7, '0');
  }

  function extract(b, arr) {
    if (!b || !b.t) return;
    const push = (lines) => {
      const clean = lines.map(x => String(x));
      arr.push({ h: clipHash(clean), lines: clean });
    };
    if (b.t === 'listen' && b.lines) push(b.lines);
    else if (b.t === 'response' && b.items) b.items.forEach(it => push([it.line]));
    else if (b.t === 'dictation' && b.items) b.items.forEach(s => push(['N: ' + s]));
    else if (b.t === 'vocab' && b.words) b.words.forEach(x => push(['N: ' + x.w + '.', 'N: ' + x.ex]));
    else if (b.t === 'repeat' && b.items) b.items.forEach(s => push(['N: ' + s]));
    else if (b.t === 'interview') {
      (b.qs || []).forEach(q => push(['W: ' + q]));
      (b.models || []).filter(Boolean).forEach(m => push(['M: ' + m.replace(/<[^>]+>/g, '')]));
    }
    else if (b.t === 'drill' && b.say) b.say.forEach(s => push(['N: ' + s.replace(/\*/g, '').replace(/ \/ /g, ' ')]));
    else if (b.t === 'mock') ['m1', 'up', 'down'].forEach(m => (b[m] || []).forEach(sb => extract(sb, arr)));
  }

  const out = {};
  for (const sec of ['speaking', 'listening']) {
    out[sec] = {};
    BS.sections[sec].days.forEach(d => {
      const arr = [];
      d.stages.forEach(st => (st.blocks || []).forEach(b => extract(b, arr)));
      // Deduplicate clips within the same day by hash
      const seen = new Set();
      const uniq = [];
      arr.forEach(item => {
        if (!seen.has(item.h)) {
          seen.add(item.h);
          uniq.push(item);
        }
      });
      out[sec][d.n] = uniq;
    });
  }
  out['listening-hard'] = {};
  const hs = (BS.hardSets && BS.hardSets.listening) || {};
  for (const [dayKey, hb] of Object.entries(hs)) {
    const arr = [];
    (hb.variants || []).forEach(v => v.forEach(sb => extract(sb, arr)));
    const seen = new Set();
    const uniq = [];
    arr.forEach(item => {
      if (!seen.has(item.h)) {
        seen.add(item.h);
        uniq.push(item);
      }
    });
    out['listening-hard'][dayKey] = uniq;
  }
  return out;
}"""


async def extract_all_days():
    fake_src = (
        (ROOT / "tests" / "test_stu.py")
        .read_text(encoding="utf-8")
        .split("async def open_page")[0]
        .split("import asyncio, json")[1]
        .replace("from playwright.async_api import async_playwright", "")
    )
    ns = {}
    exec(fake_src, ns)
    fake_js = ns["FAKE"]

    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = await br.new_context()
        await ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith("file:") else r.abort())
        page = await ctx.new_page()
        await ctx.add_init_script(fake_js)
        await page.goto("file://" + str(ROOT / "index.html"))
        data = await page.evaluate(JS_EXTRACT)
        await br.close()
        return data


def clean_speech_text(text: str) -> str:
    t = re.sub(r"<[^>]+>", "", text)
    t = t.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    t = t.replace("\u2026", ", ").replace("...", ", ").replace("—", ", ").replace("–", " ")
    t = re.sub(r"\bTOEFL\s+iBT\b", "Toe-ful I B T", t, flags=re.I)
    t = re.sub(r"\bTOEFL\b", "Toe-ful", t, flags=re.I)
    t = re.sub(r"\biBT\b", "I B T", t, flags=re.I)
    t = re.sub(r"\s+", " ", t).strip()
    return t


def parse_line(raw: str):
    m = re.match(r"^([A-Z]{1,2}):\s*([\s\S]*)$", raw)
    if m:
        r = m.group(1)[0]
        role = r if r in ("W", "M") else "N"
        txt = m.group(2).strip()
    else:
        role = "N"
        txt = raw.strip()
    return role, clean_speech_text(txt)


def probe_duration(path: Path) -> float:
    proc = subprocess.run(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        check=True, capture_output=True, text=True,
    )
    return float(proc.stdout.strip())


def ensure_silence(seconds: float) -> Path:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    ms = int(round(seconds * 1000))
    p = CACHE_DIR / f"sil_{ms}ms.mp3"
    if not p.exists():
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error",
                "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                "-t", f"{seconds:.3f}",
                "-c:a", "libmp3lame", "-b:a", "48k",
                str(p),
            ],
            check=True,
        )
    return p


def pick_voice(role: str, clip_hash: str) -> str:
    pool = VOICE_POOLS.get(role, VOICE_POOLS["N"])
    idx = int(hashlib.md5(f"{role}:{clip_hash}".encode("utf-8")).hexdigest()[:8], 16) % len(pool)
    return pool[idx]


async def synth_line(sem: asyncio.Semaphore, role: str, voice: str, text: str):
    key = hashlib.sha1(f"s1|{voice}|{text}".encode("utf-8")).hexdigest()[:16]
    mp3_path = CACHE_DIR / f"{role}_{key}.mp3"
    dur_path = CACHE_DIR / f"{role}_{key}.dur"

    if mp3_path.exists() and dur_path.exists() and mp3_path.stat().st_size > 200:
        return mp3_path, float(dur_path.read_text().strip())

    candidates = [voice] + [v for v in VOICE_POOLS.get(role, []) + FALLBACK_VOICES.get(role, []) if v != voice]
    last_err = None
    async with sem:
        for attempt in range(4):
            v = candidates[min(attempt, len(candidates) - 1)]
            try:
                comm = edge_tts.Communicate(text, v, rate="+0%")
                buf = bytearray()
                async for chunk in comm.stream():
                    if chunk["type"] == "audio":
                        buf.extend(chunk["data"])
                if len(buf) > 200:
                    CACHE_DIR.mkdir(parents=True, exist_ok=True)
                    mp3_path.write_bytes(bytes(buf))
                    dur = round(probe_duration(mp3_path), 3)
                    dur_path.write_text(str(dur))
                    return mp3_path, dur
            except Exception as e:
                last_err = e
                await asyncio.sleep(0.7 * (attempt + 1))
    raise RuntimeError(f"Failed TTS for [{role}/{voice}] {text[:60]!r}: {last_err}")


async def build_day(sem: asyncio.Semaphore, sec: str, day_num: int, clips: list, force: bool = False):
    folder = "listening" if sec == "listening-hard" else sec
    prefix = "h" if sec == "listening-hard" else "d"
    pack = f"{folder}/{prefix}{day_num:02d}"
    out_dir = AUDIO_ROOT / folder
    out_mp3 = out_dir / f"{prefix}{day_num:02d}.mp3"
    out_js = out_dir / f"{prefix}{day_num:02d}.js"

    if not force and out_mp3.exists() and out_js.exists() and out_mp3.stat().st_size > 2000:
        print(f"[skip] {pack} (already generated)", flush=True)
        return

    tasks = []
    parsed_clips = []
    for c in clips:
        ch = c["h"]
        role_voices = {}
        line_refs = []
        for raw in c["lines"]:
            role, text = parse_line(raw)
            if not text:
                continue
            if role not in role_voices:
                role_voices[role] = pick_voice(role, ch)
            idx = len(tasks)
            tasks.append(synth_line(sem, role, role_voices[role], text))
            line_refs.append((role, idx))
        if line_refs:
            parsed_clips.append((ch, line_refs))

    results = await asyncio.gather(*tasks)

    sil_line = ensure_silence(LINE_GAP)
    sil_clip = ensure_silence(CLIP_GAP)
    sil_line_dur = probe_duration(sil_line)
    sil_clip_dur = probe_duration(sil_clip)

    concat_files = []
    clips_map = {}
    cursor = 0.0

    for ci, (ch, line_refs) in enumerate(parsed_clips):
        clip_start = round(cursor, 3)
        line_spans = []
        for li, (role, res_idx) in enumerate(line_refs):
            mp3_path, dur = results[res_idx]
            ls = round(cursor - clip_start, 3)
            le = round(ls + dur, 3)
            line_spans.append([role, ls, le])
            concat_files.append(mp3_path)
            cursor += dur
            if li < len(line_refs) - 1:
                concat_files.append(sil_line)
                cursor += sil_line_dur
        clip_end = round(cursor, 3)
        clips_map[ch] = {"s": clip_start, "e": clip_end, "l": line_spans}
        if ci < len(parsed_clips) - 1:
            concat_files.append(sil_clip)
            cursor += sil_clip_dur

    out_dir.mkdir(parents=True, exist_ok=True)
    list_file = CACHE_DIR / f"concat_{folder}_{prefix}{day_num:02d}.txt"
    list_file.write_text("\n".join(f"file '{p.as_posix()}'" for p in concat_files) + "\n", encoding="utf-8")

    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-f", "concat", "-safe", "0", "-i", str(list_file),
            "-c:a", "libmp3lame", "-b:a", "32k", "-ar", "24000", "-ac", "1",
            str(out_mp3),
        ],
        check=True,
    )

    actual_dur = round(probe_duration(out_mp3), 3)
    manifest = {"v": 1, "pack": pack, "dur": actual_dur, "clips": clips_map}
    js_payload = (
        f'(window.__CLIP_AUDIO=window.__CLIP_AUDIO||{{}})[{json.dumps(pack)}]='
        f'{json.dumps(manifest, ensure_ascii=False, separators=(",", ":"))};\n'
    )
    out_js.write_text(js_payload, encoding="utf-8")
    kb = out_mp3.stat().st_size / 1024
    jkb = out_js.stat().st_size / 1024
    print(f"[ok] {pack:14s} | {len(parsed_clips):3d} clips | {len(tasks):3d} lines | {actual_dur:6.1f}s | {kb:7.1f} KB mp3 + {jkb:4.1f} KB js", flush=True)


def parse_days(spec: str):
    if not spec:
        return list(range(1, 18))
    out = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-", 1)
            out.extend(range(int(a), int(b) + 1))
        elif part:
            out.append(int(part))
    return sorted(set(out))


async def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--section", choices=["speaking", "listening", "listening-hard", "all"], default="all")
    parser.add_argument("--days", default="1-17", help="Day range or list, e.g. 1-9 or 1,2,3")
    parser.add_argument("--concurrency", type=int, default=8)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    all_data = await extract_all_days()
    secs = ["speaking", "listening", "listening-hard"] if args.section == "all" else [args.section]
    days = parse_days(args.days)
    sem = asyncio.Semaphore(args.concurrency)

    for sec in secs:
        for d in days:
            clips = all_data.get(sec, {}).get(str(d)) or all_data.get(sec, {}).get(d)
            if clips:
                await build_day(sem, sec, d, clips, force=args.force)
    print("DONE!", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
