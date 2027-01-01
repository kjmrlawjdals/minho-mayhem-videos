# -*- coding: utf-8 -*-
from n0101_base import *
from common import shot

def fn(page):
 try:
  print('HEADER',page.inner_text('header').replace('\n',' | ')[:650])
 except Exception as e:
  print('HEADER_ERR',repr(e))
 reels=page.evaluate(r"""() => [...document.querySelectorAll('main a[href*="/reel/"]')].slice(0,12).map(e=>[e.getAttribute('href'),e.innerText.replace(/\s+/g,' ').trim()])""")
 print('OUR_REELS',json.dumps(reels,ensure_ascii=False))
 try:
  f=page.locator('header a, header button, header li').filter(has_text='팔로워').first
  f.click(timeout=8000)
  page.wait_for_timeout(3500)
  guard(page)
  d=page.locator('div[role="dialog"]')
  if d.count():
   for _ in range(4):
    page.evaluate(r"""() => { const ds=[...document.querySelectorAll('div[role="dialog"] div')].filter(x => x.scrollHeight > x.clientHeight + 40); if(ds.length) ds[ds.length-1].scrollTop=ds[ds.length-1].scrollHeight; }""")
    page.wait_for_timeout(1200)
   print('FOLLOWERS',d.last.inner_text()[:6000].replace('\n',' | '))
   page.keyboard.press('Escape')
  else: print('NO_FOLLOWER_DIALOG')
 except Exception as e:
  print('FOLLOWER_ERR',repr(e))

 go(page,'https://www.instagram.com/notifications/',5500)
 txt=page.inner_text('body').split('\n소개\n')[0]
 print('=== NOTIF ===',page.url)
 print(txt[:7500].replace('\n',' | '))
 shot(page,os.path.join(BASE,'n0101_notif.png'))
 rows=page.evaluate(r"""() => [...document.querySelectorAll('a[href*="/p/"],a[href*="/reel/"],a[href*="/accounts/activity"]')].slice(0,80).map(a=>{
 let e=a;
 for(let i=0;i<5 && e.parentElement;i++){if((e.innerText||'').length>25)break;e=e.parentElement;}
 return [a.getAttribute('href'),(e.innerText||'').replace(/\s+/g,' ').slice(0,260)];
 })""")
 for r in rows:
  if r[1]: print('NLINK',json.dumps(r,ensure_ascii=False))

 ids=['DhollJvgqoY','DhmAZrKgQ-n','Dhjb6deAI1H','Dhg2gseg-6J','DheSvEYgvz2','DhcIyuZAX-z','DhZJGIzgE0n','DhWkXhOg0ei','DhT_LZUgAMu']
 for href,_ in reels[:7]:
  rid=href.split('/reel/')[1].strip('/')
  if rid not in ids: ids.append(rid)
 for rid in ids:
  try:
   go(page,f'https://www.instagram.com/p/{rid}/',3500)
   expand(page)
   guard(page)
   print('=== OWN',rid,'===')
   print(maintext(page,4500))
   print('META',page.evaluate("() => [...document.querySelectorAll('meta[property=\"og:description\"],meta[name=\"description\"]')].map(m=>m.content)"))
   time.sleep(random.uniform(1,2.5))
  except Exception as e:
   print('OWN_ERR',rid,repr(e))

 go(page,'https://www.instagram.com/minho.mayhem.toons/reels/',4000)
 print('FINAL_HEADER',page.inner_text('header').replace('\n',' | ')[:650] if page.locator('header').count() else '')
 print('FINAL_REELS',json.dumps(page.evaluate(r"""() => [...document.querySelectorAll('main a[href*="/reel/"]')].slice(0,12).map(e=>[e.getAttribute('href'),e.innerText.replace(/\s+/g,' ').trim()])"""),ensure_ascii=False))
run('n0101_scan',fn)
