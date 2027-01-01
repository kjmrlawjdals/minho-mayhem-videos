# -*- coding: utf-8 -*-
import sys, time, json, random, datetime, re, os, traceback
BASE = r'C:\Users\kjmrl\minho-insta'
WARN = ['나중에 다시 시도', '작업을 차단', '일시적으로 차단', '의심스러운 활동', '계정이 제한', '사람인지 확인', '조치가 필요', 'Try Again Later', '계정이 정지', 'Action Blocked', '본인 확인', '보안 코드를 입력']

def init(name):
    sys.stdout = open(os.path.join(BASE, name + '_out.txt'), 'w', encoding='utf-8', buffering=1)
    sys.stderr = sys.stdout

def guard(page):
    t = page.inner_text('body')
    hits = [w for w in WARN if w in t]
    login = page.locator('input[name="password"]').count() > 0
    if hits or login or any(x in page.url for x in ['/accounts/login','/challenge','/accounts/suspended','/two_factor']):
        print('WARN_STOP', hits, login, page.url, flush=True)
        with open(os.path.join(BASE, 'n0101_stop.txt'),'w',encoding='utf-8') as f:
            f.write(str([hits,login,page.url]))
        raise SystemExit(9)

def go(page, url, wait=3500):
    assert url.startswith('https://www.instagram.com/'), url
    page.goto(url, wait_until='domcontentloaded', timeout=40000)
    page.wait_for_timeout(wait)
    guard(page)

def maintext(page, n=3000):
    if page.locator('main').count():
        return page.locator('main').first.inner_text()[:n].replace('\n',' | ')
    return page.inner_text('body')[:n].replace('\n',' | ')

def expand(page, limit=4):
    for _ in range(4):
        loc = page.locator('main').get_by_text(re.compile(r'답글.*보기'))
        clicked = 0
        for i in range(min(loc.count(), limit)):
            try:
                item = loc.nth(i)
                tx = item.inner_text(timeout=800).strip()
                if len(tx)<30 and '숨기기' not in tx and item.is_visible():
                    item.click(timeout=1500)
                    clicked += 1
                    page.wait_for_timeout(1000)
                    break
            except Exception:
                pass
        if not clicked:
            break

def run(name, fn):
    init(name)
    from playwright.sync_api import sync_playwright
    from common import verify_account
    if os.path.exists(os.path.join(BASE,'n0101_stop.txt')):
        print('PREVIOUS STOP; abort')
        raise SystemExit(9)
    with sync_playwright() as p:
        b = p.chromium.connect_over_cdp('http://127.0.0.1:9222', timeout=20000)
        ctx = b.contexts[0]
        page = ctx.new_page()
        try:
            go(page,'https://www.instagram.com/minho.mayhem.toons/reels/',4500)
            ok = verify_account(page)
            print('ACCOUNT_OK',ok,page.url,datetime.datetime.now().isoformat(timespec='seconds'))
            assert ok,'Account mismatch'
            fn(page)
        except SystemExit:
            raise
        except Exception:
            traceback.print_exc()
        finally:
            try:
                page.close()
                print('OWN_TAB_CLOSED')
            except Exception as ex:
                print('CLOSE_ERR',ex)
