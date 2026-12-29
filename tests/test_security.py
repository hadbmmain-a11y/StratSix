import asyncio
import os
import re
from pathlib import Path
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = Path(os.path.dirname(HERE))

exec(
    open(os.path.join(HERE, "test_stu.py"))
    .read()
    .split("async def open_page")[0]
    .split("import asyncio, json")[1]
    .replace("from playwright.async_api import async_playwright", "")
)


async def main():
    # 1. Static checks: Supabase SRI attribute and C2 SQL migration
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    m = re.search(
        r'<script[^>]+src="https://cdn\.jsdelivr\.net/npm/@supabase/supabase-js@2\.119\.2/dist/umd/supabase\.js"[^>]*>',
        html,
    )
    assert m, "Pinned Supabase UMD script tag not found"
    tag = m.group(0)
    assert 'integrity="sha384-' in tag, "Supabase script missing SHA-384 SRI"
    assert 'crossorigin="anonymous"' in tag, "Supabase script missing crossorigin=anonymous"
    assert 'http-equiv="Content-Security-Policy"' in html, "index.html missing CSP meta tag"
    assert 'name="referrer" content="strict-origin-when-cross-origin"' in html, "index.html missing Referrer-Policy"

    priv = (ROOT / "privacy.html").read_text(encoding="utf-8")
    assert 'http-equiv="Content-Security-Policy"' in priv, "privacy.html missing CSP meta tag"

    sql = (ROOT / "supabase" / "migrations" / "20261229_c2_guard_scores_update.sql").read_text(encoding="utf-8").lower()
    assert "before insert or update on public.submissions" in sql
    assert "before insert or update on public.final_evaluations" in sql
    assert "tg_op = 'update'" in sql

    sql3 = (ROOT / "supabase" / "migrations" / "20261229_c3_limits_ratelimit_audit.sql").read_text(encoding="utf-8").lower()
    for needle in ("submissions_rate_limit", "ai_save_attempts", "create table if not exists public.audit_log", "file_size_limit = 26214400", "progress_state_size_limit"):
        assert needle in sql3, f"C3 migration missing {needle}"

    # 2. Browser checks: backup sanitization, safeHref URL filtering, and zero CSP errors
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = await br.new_context(viewport={"width": 1200, "height": 800})
        await ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith("file:") else r.abort())
        page = await ctx.new_page()
        errs = []
        csp_errs = []
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.on("console", lambda m: csp_errs.append(m.text) if "Content Security Policy" in m.text else None)
        await ctx.add_init_script(FAKE)
        await page.goto("file://" + str(ROOT / "index.html"))
        await page.evaluate(
            "sessionStorage.setItem('__sess',JSON.stringify({user:{id:'s1',email:'stu@x.com',user_metadata:{full_name:'Ana'}}}));"
            "sessionStorage.setItem('__role','student');"
            "localStorage.setItem('stratsix.v1',JSON.stringify({days:{},res:{},work:{},reflect:{},habits:{},tut:{},settings:{},last:null,started:new Date().toISOString()}))"
        )
        for _ in range(3):
            await page.reload()
            await page.wait_for_timeout(900)
            if await page.evaluate("!!window.__BS_TEST && window.__BS_TEST.signedIn()"):
                break

        res = await page.evaluate("""() => {
          const T = window.__BS_TEST;
          const crafted = JSON.parse('{"days":{"reading-1":{"done":true}},"teacher":true,"account":{"uid":"evil","role":"teacher"},"owner":"evil","__proto__":{"polluted":true}}');
          const clean = T.sanitizeBackup(crafted);
          return {
            hasDays: !!(clean.days && clean.days['reading-1']),
            hasTeacher: 'teacher' in clean,
            hasAccount: 'account' in clean,
            hasOwner: 'owner' in clean,
            polluted: ({}).polluted === true,
            jsBlocked: T.safeHref('javascript:alert(1)') === '',
            dataBlocked: T.safeHref('data:text/html,<script>alert(1)</script>') === '',
            httpBlocked: T.safeHref('http://insecure.example.com') === '',
            httpsAllowed: T.safeHref('https://example.com/report') === 'https://example.com/report'
          };
        }""")
        assert res["hasDays"], f"Expected valid days preserved: {res}"
        assert not res["hasTeacher"] and not res["hasAccount"] and not res["hasOwner"], f"Privileged fields leaked: {res}"
        assert not res["polluted"], f"Prototype polluted: {res}"
        assert res["jsBlocked"] and res["dataBlocked"] and res["httpBlocked"] and res["httpsAllowed"], f"safeHref failed: {res}"

        # 3. End-to-end backup restore UI check: student cannot gain teacher=true via restore box
        await page.locator("#share summary").click()
        await page.locator("#restore-code").fill('{"days":{"reading-1":{"done":true}},"teacher":true,"account":{"uid":"evil","role":"teacher"}}')
        await page.locator('button:has-text("Restore progress")').click()
        await page.wait_for_timeout(400)
        after = await page.evaluate("(() => { const s = window.__BS_TEST.S(); return {teacher: !!s.teacher, role: s.account && s.account.role, uid: s.account && s.account.uid, day1: !!(s.days && s.days['reading-1'])}; })()")
        assert not after["teacher"] and after["role"] == "student" and after["uid"] == "s1", f"Privilege escalation via backup restore: {after}"
        assert after["day1"], f"Legitimate progress not restored: {after}"

        assert not errs, f"Page errors: {errs}"
        assert not csp_errs, f"CSP console errors: {csp_errs}"
        print("PASS: SRI, CSP, C2/C3 SQL migrations, backup sanitization, and safeHref verified")
        await br.close()


if __name__ == "__main__":
    asyncio.run(main())
