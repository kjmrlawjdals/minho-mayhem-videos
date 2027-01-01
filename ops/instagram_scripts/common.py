# -*- coding: utf-8 -*-
import base64
def shot(page, path):
    try:
        page.screenshot(path=path, timeout=8000)
    except Exception:
        cdp = page.context.new_cdp_session(page)
        data = cdp.send('Page.captureScreenshot', {'format':'png'})['data']
        open(path,'wb').write(base64.b64decode(data))
def verify_account(page):
    return page.evaluate("""() => [...document.querySelectorAll('a[href="/minho.mayhem.toons/"] img')].some(i => (i.alt||'').includes('minho.mayhem.toons'))""")
def get_page(p):
    b = p.chromium.connect_over_cdp('http://127.0.0.1:9222', timeout=20000)
    ctx = b.contexts[0]
    return [pg for pg in ctx.pages if 'instagram.com' in pg.url][0]
