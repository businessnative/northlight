# Hero vertical ruler visibility + sticky side blocks staying inside their section. usage: python3 tools/sticky_check.py <out folder> [screenshot.png]
import asyncio, os, sys
from playwright.async_api import async_playwright
SEL = ".sit-head,.steps-head,.faq-aside,.person-photo"
async def main(folder, out):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"))
        pg = await (await b.new_context(viewport={"width":1440,"height":900})).new_page()
        await pg.goto(f"file://{folder}/index.html"); await pg.wait_for_timeout(3500)
        r = await pg.evaluate("""() => {const e=document.querySelector('.ruler--v'); if(!e) return 'nincs'; const s=getComputedStyle(e), r=e.getBoundingClientRect(); return [Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height),s.opacity,s.visibility,s.display]}""")
        print("ruler--v:", r)
        if out: await pg.screenshot(path=out)
        bad = 0
        for vw, vh in [(1440,900),(1280,720),(1024,700),(1440,660)]:
            ctx = await b.new_context(viewport={"width":vw,"height":vh}); q = await ctx.new_page()
            for name in ["index.html","rolam.html","folyamat.html","kerdesek.html"]:
                await q.goto(f"file://{folder}/{name}"); await q.wait_for_timeout(500)
                h = await q.evaluate("document.documentElement.scrollHeight")
                for y in range(0, h, 120):
                    await q.evaluate(f"window.scrollTo(0,{y})")
                    res = await q.evaluate("""(sel) => { const out=[]; for (const e of document.querySelectorAll(sel)) {
                        if (getComputedStyle(e).position!=='sticky') continue;
                        const r=e.getBoundingClientRect(), sec=e.closest('section')||e.parentElement, sr=sec.getBoundingClientRect();
                        if (r.bottom > sr.bottom + 1) out.push(e.className+' kilóg a szekcióból '+Math.round(r.bottom-sr.bottom)+'px');
                        if (r.height > innerHeight - 80) out.push(e.className+' magasabb a képernyőnél'); }
                        return out; }""", SEL)
                    for m in set(res):
                        bad += 1; print(f"  {name} @{vw}x{vh} y={y}: {m}")
                        break
            await ctx.close()
        print("sticky hibák:", bad)
        await b.close()
asyncio.run(main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None))
