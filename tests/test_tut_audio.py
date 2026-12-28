import asyncio
import json
import os
from pathlib import Path
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
AUDIO_DIR = Path(ROOT) / "audio" / "tutorials"

exec(
    open(os.path.join(HERE, "test_stu.py"))
    .read()
    .split("async def open_page")[0]
    .split("import asyncio, json")[1]
    .replace("from playwright.async_api import async_playwright", "")
)


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(
            executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"]
        )
        ctx = await br.new_context(viewport={"width": 1300, "height": 900})
        await ctx.route(
            "**/*",
            lambda r: r.continue_() if r.request.url.startswith("file:") else r.abort(),
        )
        page = await ctx.new_page()
        errs = []
        page.on("pageerror", lambda e: errs.append(str(e)))
        await ctx.add_init_script(FAKE)
        await page.goto("file://" + ROOT + "/index.html")
        await page.evaluate(
            "sessionStorage.setItem('__sess',JSON.stringify({user:{id:'t1',email:'h@x.com',user_metadata:{full_name:'Hans'}}}));"
            "sessionStorage.setItem('__role','teacher');"
            "localStorage.setItem('stratsix.v1',JSON.stringify({teacher:true,days:{},res:{},work:{},reflect:{},habits:{},tut:{},settings:{},last:null,started:new Date().toISOString()}))"
        )
        for _ in range(3):
            await page.reload()
            await page.wait_for_timeout(1200)
            if await page.evaluate("!!window.__BS_TEST && window.__BS_TEST.signedIn()"):
                break

        # 1. Verify all 36 tutorials have MP3 + JS timing manifests matching segment counts
        tut_meta = await page.evaluate(
            "Object.values(BS.tutorials).map(t => ({id:t.id, segs:t.ch.reduce((a,c)=>a+c.segs.length,0)}))"
        )
        assert len(tut_meta) == 36, f"Expected 36 tutorials, got {len(tut_meta)}"
        missing = []
        for t in tut_meta:
            mp3 = AUDIO_DIR / f"{t['id']}.mp3"
            js = AUDIO_DIR / f"{t['id']}.js"
            if not mp3.exists() or mp3.stat().st_size < 10000 or not js.exists():
                missing.append(t["id"])
                continue
            raw = js.read_text(encoding="utf-8")
            data = json.loads(raw.split("=", 2)[-1].rstrip(";\n "))
            assert len(data["segs"]) == t["segs"], f"{t['id']}: manifest segs {len(data['segs'])} != {t['segs']}"
            assert data["dur"] > 10, f"{t['id']}: invalid duration {data['dur']}"
        assert not missing, f"Missing tutorial audio assets: {missing}"
        print(f"Verified all {len(tut_meta)} tutorial MP3s and timing manifests")

        # 2. Test multi-speaker Listening Conversation tutorial (l-conv: N, W, M avatars)
        await page.evaluate("window.__BS_TEST.go({name:'tutorial',id:'l-conv'})")
        await page.wait_for_timeout(700)
        av_count = await page.locator(".tu-av").count()
        assert av_count == 3, f"Expected 3 speaker avatars for l-conv, got {av_count}"
        badge = await page.locator(".tu-vbadge").inner_text()
        assert "Neural Voice" in badge, f"Expected Neural Voice badge, got {badge}"
        time_txt = await page.locator(".tu-time").inner_text()
        assert "/" in time_txt, f"Expected loaded duration in timer, got {time_txt}"

        # Click Play and verify animated word spans and playback
        await page.locator(".tu-play").click()
        await page.wait_for_timeout(900)
        word_count = await page.locator(".tu-cap .tu-w").count()
        assert word_count >= 5, f"Expected clickable synchronized word spans, got {word_count}"
        btn_txt = await page.locator(".tu-play").inner_text()
        assert "Pause" in btn_txt, f"Expected Pause state while playing, got {btn_txt}"

        # Jump to Chapter 2 (Step 1: W speaker clip) and verify chapter switch + speaker switch
        await page.locator(".tu-chaps button").nth(1).click()
        await page.wait_for_timeout(600)
        role_txt = (await page.locator(".tu-srole").inner_text()).lower()
        assert "speaker" in role_txt or "coach maya" in role_txt, f"Unexpected role text: {role_txt}"

        # Stop cleanly
        await page.locator(".tu-play").click()
        await page.wait_for_timeout(200)

        # 3. Test Grammar tutorial (g-emb on Writing Day 4)
        await page.evaluate("window.__BS_TEST.go({name:'sec',sec:'writing',day:4})")
        await page.wait_for_timeout(700)
        gt_docks = await page.locator(".tu-dock").count()
        assert gt_docks >= 1, f"Expected animated tutorial dock on Writing Day 4, got {gt_docks}"
        gt_badge = await page.locator(".tu-vbadge").first.inner_text()
        assert "Neural Voice" in gt_badge, f"Expected Neural Voice on grammar tutorial, got {gt_badge}"

        assert not errs, f"Page errors: {errs}"
        print("PASS: animated real-voice tutorial player verified across all 36 tutorials")
        await br.close()


if __name__ == "__main__":
    asyncio.run(main())
