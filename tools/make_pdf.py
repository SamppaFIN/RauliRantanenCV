"""Renders the web page into the downloadable PDF CVs (same look as the site), one per language.

Usage (from the repo root):  python3 tools/make_pdf.py
Needs Playwright for Python (pip install playwright && playwright install chromium).
Writes liitteet/Rauli_Rantanen_CV.pdf, _EN.pdf and _SV.pdf. What goes into the PDF is set by the
@media print rules in index.html (no navigation, download buttons or video; blocks kept whole).
"""
import asyncio
import functools
import http.server
import os
import shutil
import sys
import threading

from playwright.async_api import async_playwright

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.')
OUT = {'fi': 'Rauli_Rantanen_CV.pdf', 'en': 'Rauli_Rantanen_CV_EN.pdf', 'sv': 'Rauli_Rantanen_CV_SV.pdf'}
SCALE = 0.75  # lays the page out about 1060 px wide, like a desktop browser, then fits it to A4


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def serve():
    handler = functools.partial(QuietHandler, directory=ROOT)
    httpd = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


async def main():
    httpd = serve()
    port = httpd.server_address[1]
    async with async_playwright() as p:
        chrome = shutil.which('google-chrome') or shutil.which('chromium')
        browser = await p.chromium.launch(executable_path=chrome) if chrome else await p.chromium.launch()
        for lang, name in OUT.items():
            ctx = await browser.new_context(viewport={'width': 1240, 'height': 1754})
            page = await ctx.new_page()
            await page.goto('http://127.0.0.1:%d/?lang=%s' % (port, lang), wait_until='networkidle')
            await page.wait_for_function('l => document.documentElement.dataset.i18nReady === l', arg=lang)
            await page.evaluate('document.fonts.ready')
            await page.emulate_media(media='print')
            await page.pdf(path=os.path.join(ROOT, 'liitteet', name), format='A4', print_background=True,
                           scale=SCALE, prefer_css_page_size=True)
            await ctx.close()
            print('wrote liitteet/' + name)
        await browser.close()
    httpd.shutdown()


asyncio.run(main())
