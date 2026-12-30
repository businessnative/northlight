# -*- coding: utf-8 -*-
"""Screenshots plus basic checks (console errors, horizontal overflow) with Playwright."""
import sys, os, asyncio
from playwright.async_api import async_playwright

async def main(folder, pages, widths, outdir, full=True):
    os.makedirs(outdir, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"), args=["--no-sandbox"])
        for w in widths:
            ctx = await b.new_context(viewport={"width": w, "height": 900}, device_scale_factor=1)
            pg = await ctx.new_page()
            errs = []
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("requestfailed", lambda r: errs.append("FAILED " + r.url))
            for name in pages:
                await pg.goto(f"file://{folder}/{name}")
                await pg.wait_for_timeout(1500)
                h = await pg.evaluate("document.documentElement.scrollHeight")
                for y in range(0, h, 700):
                    await pg.evaluate(f"window.scrollTo(0,{y})"); await pg.wait_for_timeout(60)
                await pg.evaluate("window.scrollTo(0,0)"); await pg.wait_for_timeout(250)
                sw = await pg.evaluate("document.documentElement.scrollWidth")
                if sw > w + 1:
                    print(f"TÚLCSORDULÁS {name} @{w}: scrollWidth={sw}")
                out = os.path.join(outdir, f"{name.replace('/', '_').replace('.html','')}-{w}.png")
                await pg.screenshot(path=out, full_page=full)
            if errs:
                print(f"HIBÁK @{w}:", errs[:8])
            await ctx.close()
        await b.close()

if __name__ == "__main__":
    folder = sys.argv[1]; outdir = sys.argv[2]
    widths = [int(x) for x in sys.argv[3].split(",")]
    pages = sys.argv[4].split(",")
    asyncio.run(main(folder, pages, widths, outdir))
