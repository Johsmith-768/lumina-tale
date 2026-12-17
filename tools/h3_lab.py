import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();P=await b.new_page(viewport={'width':420,'height':327})
    for k in ['sword','bow','dagger','mace','katar','staff']:
      for s in [1,2,3]:
        await P.goto(f'http://localhost:8765/pr/h3lab.html?k={k}&s={s}');await P.evaluate("document.fonts.ready");await P.wait_for_timeout(120)
        await P.screenshot(path=f'/tmp/h3/lab_{k}_{s}.png',omit_background=True)
    await b.close()
asyncio.run(main())
