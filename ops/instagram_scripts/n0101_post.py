# -*- coding: utf-8 -*-
import sys, random, time, datetime, os
sys.stdout = open(r'C:\Users\kjmrl\minho-insta\n0101_post_out.txt','w',encoding='utf-8',buffering=1)
sys.stderr = sys.stdout
import hashlib
assert hashlib.sha256(open(r'C:\Users\kjmrl\minho-insta\ep22_final.mp4','rb').read()).hexdigest() == '49e6a7f00177e4d0bcdb4616871a63ea21c671db7c56608594778e3278c1bed9', 'SHA256 mismatch'
from playwright.sync_api import sync_playwright
from common import *

VID = r'C:\Users\kjmrl\minho-insta\ep22_final.mp4'
CAP = open(r'C:\Users\kjmrl\minho-insta\n0101_caption.txt', encoding='utf-8').read().strip()
FIRST_COMMENT = "거실이 이불 텐트가 됐을 때, 당신이라면? 1. 일단 사진부터 찍기 2. 같이 캠핑하기"
WARN = ['사람인지 확인', '계정이 정지', '나중에 다시 시도', 'Try Again Later', '작업을 차단', '일시적으로 차단', '의심스러운 활동', 'suspicious', '계정이 제한', '정지']

JS_AI = r"""e => {
  const t=[...e.querySelectorAll('span,div')].find(x=>x.childElementCount==0 && x.innerText.trim()=='AI 레이블 추가');
  let row=t;
  for(let i=0;i<6&&row;i++){
    if(row.querySelector('input[type=checkbox],[role=switch]')) break;
    row=row.parentElement;
  }
  const s=row && row.querySelector('input[type=checkbox],[role=switch]');
  if(!s) return null;
  const pr=s.parentElement.getBoundingClientRect();
  return {checked:s.checked, px:pr.x, py:pr.y, pw:pr.width, ph:pr.height};
}"""

with sync_playwright() as p:
    browser = p.chromium.connect_over_cdp('http://127.0.0.1:9222', timeout=20000)
    page = browser.contexts[0].new_page()
    sys_page = page
    try:
        page.goto('https://www.instagram.com/minho.mayhem.toons/', wait_until='domcontentloaded', timeout=30000)
        page.wait_for_timeout(6000)
        assert verify_account(page), "Account verification failed"
        assert '팔로워' in page.inner_text('header')
        hdr_initial = page.inner_text('header')
        assert '게시물 22' in hdr_initial or '게시물\n22' in hdr_initial, 'Unexpected post count; check duplicates'
        public = page.inner_text('main')

        print('ACCOUNT_OK True', flush=True)
        body0 = page.inner_text('body')
        warns0 = [w for w in WARN if w in body0]
        if warns0:
            print('WARN_INIT', warns0, flush=True)
            raise SystemExit(4)

        prev_links = page.evaluate(r"""() => [...document.querySelectorAll('main a[href*="/p/"], main a[href*="/reel/"]')].map(e=>e.getAttribute('href'))""")
        prev_top = prev_links[0] if prev_links else ''
        print('PREV_TOP', prev_top, flush=True)
        assert prev_links, 'No profile posts found for duplicate check'
        assert not os.path.exists(r'C:\Users\kjmrl\minho-insta\n0101_share_started.txt'), 'Share already attempted; refusing duplicate'
        import re as _re
        # Check the top of both the profile grid and the Reels tab before uploading.
        checked=[]
        page.goto('https://www.instagram.com/minho.mayhem.toons/reels/', wait_until='domcontentloaded', timeout=30000)
        page.wait_for_timeout(4500)
        assert verify_account(page), 'Account verification failed'
        reel_top=page.evaluate(r"""() => [...document.querySelectorAll('main a[href*="/reel/"], main a[href*="/p/"]')].map(e=>e.getAttribute('href'))""")
        assert reel_top, 'No reels found for duplicate check'
        for link in [prev_links[0],reel_top[0]]:
            ident=_re.search(r'/(?:p|reel)/([^/]+)',link).group(1)
            if ident in checked: continue
            checked.append(ident)
            page.goto('https://www.instagram.com'+link,wait_until='domcontentloaded',timeout=30000)
            page.wait_for_timeout(4500)
            top_text=page.inner_text('main')
            assert CAP.split('\n')[0] not in top_text, 'EP22 already published; stopping'
            assert '#민호네난리법석' in top_text, 'Could not read top reel caption for duplicate check'
            print('DUPLICATE_CHECK_OK',link,flush=True)
        page.goto('https://www.instagram.com/minho.mayhem.toons/',wait_until='domcontentloaded',timeout=30000)
        page.wait_for_timeout(4500)
        assert verify_account(page), 'Account verification failed'
        assert _re.search(r'게시물\s*22(?:\D|$)',page.inner_text('header')), 'Unexpected post count'
        again=page.evaluate(r"""() => [...document.querySelectorAll('main a[href*="/p/"], main a[href*="/reel/"]')].map(e=>e.getAttribute('href'))""")
        assert again and again[0]==prev_top, 'Profile changed during duplicate check'
        ww=[w for w in WARN if w in page.inner_text('body')]
        if ww:
            print('WARN_INIT',ww,flush=True)
            raise SystemExit(4)


        # 1. Open Create dialog
        c = page.evaluate(r"""() => [...document.querySelectorAll('svg[aria-label="새로운 게시물"], svg[aria-label="만들기"], svg[aria-label="게시물"]')].map(x=>{const r=x.getBoundingClientRect();return [x.getAttribute('aria-label'),r.x+r.width/2,r.y+r.height/2,r.width,r.x]}).filter(a=>a[3]>0 && a[4]<80)""")
        print('CREATE_SVGS', c, flush=True)
        assert c, "No create button found"
        page.mouse.click(c[0][1], c[0][2])
        page.wait_for_timeout(2500)

        d = page.locator('div[role="dialog"]')
        if not d.count() or '컴퓨터에서 선택' not in d.last.inner_text():
            menu = page.evaluate(r"""() => [...document.querySelectorAll('a,div[role=button],span')].filter(x=>['게시물'].includes((x.innerText||'').trim())).map(x=>{const r=x.getBoundingClientRect();return [x.innerText.trim(),Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)]})""")
            m = [x for x in menu if x[1] < 400 and x[2] > 100 and x[3] > 0]
            assert m, f"No 게시물 menu item: {menu}"
            page.mouse.click(m[0][1]+m[0][3]/2, m[0][2]+m[0][4]/2)
            page.wait_for_timeout(3000)

        d = page.locator('div[role="dialog"]')
        assert d.count() and '컴퓨터에서 선택' in d.last.inner_text(), "Upload dialog not ready"

        # 2. Set video file
        cdp = page.context.new_cdp_session(page)
        doc = cdp.send('DOM.getDocument', {'depth': -1, 'pierce': True})
        node = cdp.send('DOM.querySelector', {'nodeId': doc['root']['nodeId'], 'selector': 'div[role="dialog"] input[type=file]'})
        assert node and node.get('nodeId'), "File input not found"
        cdp.send('DOM.setFileInputFiles', {'nodeId': node['nodeId'], 'files': [VID]})
        for i in range(18):
            page.wait_for_timeout(4000)
            dd = page.locator('div[role="dialog"]')
            t = dd.last.inner_text()[:250].replace('\n', ' | ') if dd.count() else '(no dialog)'
            print('UPLOAD_WAIT', i, t, flush=True)
            if '다음' in t:
                break

        # 3. Original crop
        original_ok = False
        d = page.locator('div[role="dialog"]').last
        if d.locator('svg[aria-label="자르기 선택"]').count():
            d.locator('svg[aria-label="자르기 선택"]').first.click()
            page.wait_for_timeout(2000)
            if d.get_by_text('원본', exact=True).count():
                d.get_by_text('원본', exact=True).first.click()
                page.wait_for_timeout(2000)
                print('ORIGINAL_CROP_OK', flush=True)
                original_ok = True

        assert original_ok, 'Original crop not selected'

        # 4. Next -> Next -> Caption
        d.get_by_text('다음', exact=True).first.click()
        page.wait_for_timeout(5000)
        d = page.locator('div[role="dialog"]').last
        d.get_by_text('다음', exact=True).first.click()
        page.wait_for_timeout(5000)
        d = page.locator('div[role="dialog"]').last

        box = d.locator('[contenteditable=true][aria-label="캡션 추가..."]').first
        box.click()
        lines = CAP.split('\n')
        for i, ln in enumerate(lines):
            if ln:
                page.keyboard.insert_text(ln)
            if i < len(lines) - 1:
                page.keyboard.press('Shift+Enter')
        page.wait_for_timeout(2000)
        d.get_by_text('minho.mayhem.toons', exact=True).first.click()
        page.wait_for_timeout(1500)
        cur = box.inner_text().strip()
        print('CAPTION_EXACT', cur == CAP, flush=True)
        if cur != CAP:
            print('EXPECTED:', repr(CAP))
            print('ACTUAL:', repr(cur))
            raise SystemExit(2)

        # 5. AI Label ON, all other switches OFF
        if not d.get_by_text('AI 레이블 추가', exact=True).count():
            if d.get_by_text('고급 설정', exact=True).count():
                d.get_by_text('고급 설정', exact=True).first.click()
                page.wait_for_timeout(2000)
        d.get_by_text('AI 레이블 추가', exact=True).first.scroll_into_view_if_needed()
        page.wait_for_timeout(1000)
        info = d.evaluate(JS_AI)
        print('AI_BEFORE', info, flush=True)
        assert info, "AI label switch not found"
        if not info['checked']:
            page.mouse.click(info['px'] + info['pw']/2, info['py'] + info['ph']/2)
            page.wait_for_timeout(2000)
        after = d.evaluate(JS_AI)
        print('AI_AFTER', after, flush=True)
        assert after and after['checked'] is True, "AI label failed to turn ON"

        switches = d.evaluate(r"""e => [...e.querySelectorAll('input[type=checkbox], [role=switch]')].map(x=>[x.checked, (x.closest('div[class]')?.parentElement?.innerText||'').slice(0,60).replace(/\n/g,' / ')])""")
        print('ALL_SWITCHES', switches, flush=True)
        checked_count = sum(1 for s in switches if s[0])
        assert checked_count == 1, f"Unexpected switches checked: {switches}"

        print('SHARE_DIALOG', d.inner_text().replace('\n',' | '), flush=True)
        shot(page, r'C:\Users\kjmrl\minho-insta\n0101_before_share.png')
        assert verify_account(page), 'Account verification failed before share'
        dw = [w for w in WARN if w in page.inner_text('body')]
        if dw:
            print('WARN_BEFORE_SHARE', dw, flush=True)
            raise SystemExit(4)
        if os.path.exists(r'C:\Users\kjmrl\minho-insta\n0101_share_started.txt'):
            raise SystemExit('Share already attempted; refusing duplicate')
        open(r'C:\Users\kjmrl\minho-insta\n0101_share_started.txt','w').write(datetime.datetime.now().isoformat())
        # 6. Share!
        assert 'minho.mayhem.toons' in d.inner_text()
        d.get_by_text('공유하기', exact=True).first.click()
        print('SHARE_CLICKED', datetime.datetime.now().isoformat(), flush=True)
        for i in range(60):
            page.wait_for_timeout(5000)
            dd = page.locator('div[role="dialog"]')
            t = dd.last.inner_text()[:250].replace('\n', ' | ') if dd.count() else '(no dialog)'
            print('SHARE_WAIT', i, t[:140], flush=True)
            sw = [w for w in WARN if w in t]
            if sw:
                print('WARN_SHARE', sw, flush=True)
                raise SystemExit(3)
            if '올릴 수 없' in t or '문제가 발생' in t or '게시할 수 없' in t:
                raise SystemExit('Share error: ' + t)
            if '공유되었' in t or '완료' in t or t == '(no dialog)':
                break

        # 7. Close dialog & verify newest Reel
        dd = page.locator('div[role="dialog"]')
        if dd.count():
            try: dd.last.get_by_text('완료', exact=True).first.click(timeout=4000)
            except Exception: pass
        page.wait_for_timeout(3000)
        page.goto('https://www.instagram.com/minho.mayhem.toons/reels/', wait_until='domcontentloaded', timeout=30000)
        page.wait_for_timeout(6000)
        assert verify_account(page)
        print('HEADER_AFTER', page.inner_text('header').replace('\n', ' | ')[:250], flush=True)
        links = page.evaluate(r"""() => [...document.querySelectorAll('main a[href*="/p/"], main a[href*="/reel/"]')].map(e=>e.getAttribute('href'))""")
        print('REEL_LINKS', links[:3], flush=True)
        assert links and links[0] != prev_top and links[0] not in prev_links and 'DhmAZrKgQ-n' not in links[0], f"New reel not at top yet: {links[:3]}"
        import re
        def post_ids(ls):
            return [m.group(1) for x in ls for m in [re.search(r'/(?:p|reel)/([^/]+)', x)] if m]
        assert post_ids([links[0]])[0] not in post_ids(prev_links), 'Top reel existed before sharing'
        reel_url = 'https://www.instagram.com' + links[0]
        page.goto(reel_url, wait_until='domcontentloaded', timeout=30000)
        page.wait_for_timeout(6000)
        print('NEW_REEL_URL', page.url, flush=True)
        body_txt = page.inner_text('body').split('\nMeta\n')[0]
        print('HAS_AI_LABEL', 'AI 콘텐츠' in body_txt, flush=True)
        print('VIDEOS', page.evaluate(r"""() => [...document.querySelectorAll('video')].map(v=>[v.duration, v.videoWidth, v.videoHeight])"""), flush=True)
        print('BODY_HEAD', body_txt[:900].replace('\n', ' | '), flush=True)

        main_text = page.inner_text('main')
        verified = all(ln in main_text for ln in CAP.split('\n') if ln.strip())
        print('PUBLISHED_CAPTION_MATCH', verified, flush=True)
        assert verified, 'Published caption mismatch or wrong reel'
        final_warns = [w for w in WARN if w in page.inner_text('body')]
        if final_warns:
            print('WARN_STOP', final_warns, flush=True)
            raise SystemExit(3)
        import json as _json
        with open(r'C:\Users\kjmrl\minho-insta\n0101_published.json','w',encoding='utf-8') as fh:
            _json.dump({'reel_url':page.url,'shared_at':open(r'C:\Users\kjmrl\minho-insta\n0101_share_started.txt').read()},fh)

        # 8. Post & pin first comment
        page.wait_for_timeout(16000)
        pw = [w for w in WARN if w in page.inner_text('body')]
        if pw:
            print('WARN_STOP', pw, flush=True)
            raise SystemExit(3)
        box = page.locator('textarea[aria-label*="댓글"], textarea[placeholder*="댓글"]').first
        box.click()
        page.wait_for_timeout(800)
        box = page.locator('textarea[aria-label*="댓글"], textarea[placeholder*="댓글"]').first
        for ch in FIRST_COMMENT:
            page.keyboard.type(ch)
            time.sleep(random.uniform(0.03, 0.08))
        page.wait_for_timeout(1000)
        val = box.input_value().strip()
        assert val == FIRST_COMMENT, f"Comment mismatch: {val!r}"
        post = page.get_by_role('button', name='게시', exact=True)
        if post.count() == 0:
            post = page.locator('div[role="button"]').filter(has_text='게시')
        post.first.click()
        page.wait_for_timeout(5000)
        t = page.evaluate("() => document.body.innerText")
        print('COMMENT_POSTED', FIRST_COMMENT[:12] in t, flush=True)
        warns = [w for w in WARN if w in t]
        print('WARN', warns, flush=True)
        if warns:
            raise SystemExit(3)

        page.wait_for_timeout(2000)
        page.locator('span', has_text='거실이 이불 텐트가 됐을 때').first.hover()
        page.wait_for_timeout(1200)
        opts = page.locator('svg[aria-label="댓글 옵션"]')
        if opts.count():
            opts.first.click()
            page.wait_for_timeout(2000)
            d = page.locator('div[role="dialog"]')
            dt = d.last.inner_text() if d.count() else ''
            if '댓글 고정' in dt:
                d.last.get_by_text('댓글 고정', exact=True).first.click()
                page.wait_for_timeout(2500)
                dd = page.locator('div[role="dialog"]')
                if dd.count() and '고정' in dd.last.inner_text():
                    try: dd.last.get_by_text('고정', exact=True).first.click(timeout=4000); page.wait_for_timeout(2500)
                    except Exception: pass
        page.reload(wait_until='domcontentloaded', timeout=30000)
        page.wait_for_timeout(5000)
        pinned = page.evaluate(r"""() => [...document.querySelectorAll('svg[aria-label]')].map(s=>s.getAttribute('aria-label')).filter(a=>a.includes('고정'))""")
        print('PINNED_ICON', pinned, flush=True)
        shot(page, r'C:\Users\kjmrl\minho-insta\n0101_posted.png')
        print('FINAL_MAIN', page.inner_text('main').replace('\n',' | ')[:2500], flush=True)
        print('FINAL_PINNED_TEXT', '고정' in page.inner_text('main'), flush=True)
        print('DONE_POST', page.url, flush=True)
    finally:
        if not page.is_closed():
            page.close()
