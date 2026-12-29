import asyncio
import json
import os
from pathlib import Path
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
AUDIO_ROOT = Path(ROOT) / "audio"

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
            executable_path="/usr/bin/google-chrome",
            args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"],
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

        # 1. Verify all 17 Speaking + 17 Listening day bundles + 15 Listening Extra Hard Set bundles
        for sec in ("speaking", "listening"):
            sec_dir = AUDIO_ROOT / sec
            for d in range(1, 18):
                mp3 = sec_dir / f"d{d:02d}.mp3"
                js = sec_dir / f"d{d:02d}.js"
                assert mp3.exists() and mp3.stat().st_size > 5000, f"Missing/tiny {mp3}"
                assert js.exists(), f"Missing {js}"
                raw = js.read_text(encoding="utf-8")
                data = json.loads(raw.split("=", 2)[-1].rstrip(";\n "))
                assert data["dur"] > 10 and len(data["clips"]) >= 10, f"Invalid manifest {js}"
        for d in range(2, 17):
            mp3 = AUDIO_ROOT / "listening" / f"h{d:02d}.mp3"
            js = AUDIO_ROOT / "listening" / f"h{d:02d}.js"
            assert mp3.exists() and mp3.stat().st_size > 5000, f"Missing/tiny {mp3}"
            assert js.exists(), f"Missing {js}"
            raw = js.read_text(encoding="utf-8")
            data = json.loads(raw.split("=", 2)[-1].rstrip(";\n "))
            assert data["dur"] > 10 and len(data["clips"]) >= 10, f"Invalid manifest {js}"
        print("Verified all 34 Speaking & Listening + 15 Listening Extra Hard Set neural MP3 bundles")

        # 2. Verify Speaking Day 1 animated avatar player (no subtitles)
        await page.evaluate("window.__BS_TEST.go({name:'sec',sec:'speaking',day:1})")
        await page.wait_for_timeout(800)
        sp_players = await page.locator(".player.pl-anim").count()
        assert sp_players >= 10, f"Expected >=10 animated players on Speaking Day 1, got {sp_players}"
        sp_badge = await page.locator(".player.pl-anim .pl-badge").first.inner_text()
        assert "Neural Voice" in sp_badge, f"Expected Neural Voice on Speaking Day 1, got {sp_badge}"
        # Confirm NO subtitles inside .player.pl-anim
        assert await page.locator(".player.pl-anim .tu-cap").count() == 0
        # Click play and verify active state + avatar pulse
        await page.locator(".player.pl-anim .play").first.click()
        await page.wait_for_timeout(500)
        assert await page.locator(".player.pl-anim.on").count() == 1
        assert await page.locator(".player.pl-anim.on .pl-av.on.spk").count() == 1
        await page.locator(".player.pl-anim.on .play").click()
        await page.wait_for_timeout(200)

        # 3. Verify Listening Day 6 multi-speaker conversation player (2 avatars: Woman & Man)
        await page.evaluate("window.__BS_TEST.go({name:'sec',sec:'listening',day:6})")
        await page.wait_for_timeout(800)
        li_players = await page.locator(".player.pl-anim").count()
        assert li_players >= 5, f"Expected animated players on Listening Day 6, got {li_players}"
        dual_cast = await page.evaluate(
            "[...document.querySelectorAll('.player.pl-anim')].some(p => p.querySelectorAll('.pl-av').length >= 2)"
        )
        assert dual_cast, "Expected at least one multi-speaker conversation player with 2 animated avatars on Listening Day 6"
        li_badge = await page.locator(".player.pl-anim .pl-badge").first.inner_text()
        assert "Neural Voice" in li_badge, f"Expected Neural Voice on Listening Day 6, got {li_badge}"

        # 4. Verify Listening Extra Hard Set Day 6 loads h06 neural voices
        await page.evaluate("window.__BS_TEST.go({name:'hard',sec:'listening',day:6})")
        await page.wait_for_timeout(800)
        hs_players = await page.locator(".player.pl-anim").count()
        assert hs_players >= 5, f"Expected animated players on Listening Extra Set Day 6, got {hs_players}"
        hs_badge = await page.locator(".player.pl-anim .pl-badge").first.inner_text()
        assert "Neural Voice" in hs_badge, f"Expected Neural Voice on Listening Extra Set Day 6, got {hs_badge}"

        assert not errs, f"Page errors: {errs}"
        print("PASS: animated real-voice Speaking, Listening & Extra Hard Set players verified (no subtitles)")
        await br.close()


if __name__ == "__main__":
    asyncio.run(main())
