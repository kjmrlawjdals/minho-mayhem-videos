# -*- coding: utf-8 -*-
from n0101_engage_lib import *

EXCLUDED={'Dha08-jR9HB','DhSsDBYOMOk','DhCzpWhSlNG','Dhl47N4IUKq','DhkZ7higOPp','Dhl2CUBBHbJ','DhkfE0phD8o'}

def events():
 if not os.path.exists(LEDGER): return []
 return [json.loads(l) for l in open(LEDGER,encoding='utf8') if l.strip()]

def require(kind, **kw):
 if not any(e['kind']==kind and all(e.get(k)==v for k,v in kw.items()) for e in events()):
   raise SystemExit('ACTION_NOT_VERIFIED_STOP '+str((kind,kw)))

def load_more(page, marker):
 for attempt in range(12):
  if marker in page.locator('main').inner_text(): return True
  loc=page.locator('main').get_by_text(re.compile(r'답글.*보기|댓글.*더 보기|더 많은 댓글'))
  for i in range(min(loc.count(),8)):
   try:
    it=loc.nth(i)
    if it.is_visible():
     it.click(timeout=1500)
     page.wait_for_timeout(1000)
     break
   except Exception: pass
  page.evaluate(r"""() => {const els=[...document.querySelectorAll('main div')].filter(x=>x.scrollHeight>x.clientHeight+50 && getComputedStyle(x).overflowY.match(/auto|scroll/)); for(const e of els)e.scrollTop=e.scrollHeight;}""")
  page.wait_for_timeout(1200)
  guard(page)
 return marker in page.locator('main').inner_text()

def do_reply(page,user,rid,marker,text):
 url=U(rid)
 go(page,url,3500)
 if not load_more(page,marker):
   record('reply_failed',user=user,url=url,text=text,reason='marker not found')
   raise SystemExit('REPLY MARKER MISSING')
 if present(page,text):
   record('duplicate_skip',user=user,url=url,text=text);return
 before(page)
 rc=page.evaluate(FIND,[marker,'reply'])
 if rc!='CLICKED':
   record('reply_failed',user=user,url=url,text=text,reason=rc)
   raise SystemExit('REPLY BUTTON MISSING')
 page.wait_for_timeout(1500)
 box=page.locator('textarea[aria-label*="댓글"],textarea[placeholder*="댓글"]').first
 pre=box.input_value()
 print('PREFILL',repr(pre))
 if pre.strip()!='@'+user:
   record('reply_failed',user=user,url=url,text=text,reason='Unexpected reply prefill: '+pre)
   raise SystemExit('REPLY PREFILL MISMATCH')
 box.focus()
 page.keyboard.press('Control+End')
 type_text(page,box,text)
 guard(page)
 begin(page,'comments',type='reply',user=user,url=url,text=text)
 try:
   val=submit(page,box,text)
 finally:
   after()
 ok=present(page,text)
 if not ok:
   go(page,url,4500)
   ok=load_more(page,text)
 record('comments' if ok else 'reply_failed',type='reply',user=user,url=url,text=text,actual=val)
 if not ok: raise SystemExit('REPLY_NOT_VERIFIED_STOP')


PREV=set(json.load(open(os.path.join(BASE,'n0101_previous_comments.json'),encoding='utf-8')))
EXCLUDED.update(PREV)
EXCLUDED.update(['Dhh5S9IyJeX','DheSvEYgvz2'])

def check_last(page,*allowed):
 guard(page)
 ev=events()
 if ev and ev[-1]['kind'] not in allowed:
   raise SystemExit('ACTION_NOT_VERIFIED_STOP '+str(ev[-1]))

def fn(page):
 assert not os.path.exists(LEDGER),'This run already executed; do not repeat'
 page.bring_to_front()
 comments_ok=True
 try:
  replies=[
   ('ai3d.storybox','DhmywlLhbqX','함께 봐 주셔서 정말 감사해요','감사해요 올해도 따뜻한 가족 이야기 자주 볼게요'),
   ('kongmong_daily','Dhfa6SMPi_4','@minho.mayhem.toons 😂😮','체중계가 쓰러지는 순간 저도 같이 웃었어요'),
   ('kongmong_daily','DhjQadqPnhV','@minho.mayhem.toons 🤣😂','둘이 사이좋게 나눠 먹는 모습이 마음에 남았어요'),
  ]
  for user,rid,marker,text in replies:
   assert rid not in {'Dhh5S9IyJeX','DheSvEYgvz2'}
   assert re.fullmatch(r'[가-힣 ]+',text)
   do_reply(page,user,rid,marker,text)

  items=[["mom.vs.teen2","DhcrbTbzNdA","앞치마까지 두르고 엄마처럼 잔소리하는 아들이 웃기네요"],["byeolkong_house01","Dgtwr1EB2EG","날아오른 친구를 받아서 둘이 똑같이 춤추는 모습이 귀엽네요"],["our.four.seasons.toon","DgzJxGuBYOc","엘리베이터 앞에서 한 발로 서서 양말을 신는 모습이 너무 익숙하네요"],["hi_mandong","DhFGVefTSva","아이스크림 콘에서 나온 아기가 활짝 웃어서 저도 따라 웃었어요"],["namnam.3558","DhcFfDkJbaU","아빠의 커다란 신발 앞에서 작은 손으로 끈을 잡는 딸이 귀엽네요"]]
  for user,rid,text in items:
   assert rid not in EXCLUDED,rid
   assert re.fullmatch(r'[가-힣 ]+',text)
   go(page,U(rid),3200)
   t=page.locator('main').inner_text()
   assert user in t,'Unexpected post author'
   if 'minho.mayhem.toons' in t:
    record('duplicate_skip',user=user,url=U(rid),text=text)
    continue
   like_post(page,user,rid)
   check_last(page,'likes','like_skip')
   comment(page,user,rid,text)
   guard(page)
   if not present(page,text):
    print('COMMENT_NOT_VERIFIED_STOP',rid)
    return
   go(page,U(rid),3500)
   verified=present(page,text)
   record('comment_reload_check',user=user,url=U(rid),text=text,visible=verified)
   if not verified:
    print('COMMENT_NOT_VERIFIED_AFTER_RELOAD_STOP',rid)
    return

  for user,rid in [["8090_woori_dongne","DhnNycmyIgx"],["byeoldal.couple","Dhm-YC0vYZv"],["mom_daily.log","DhnUiM_ttDR"],["ruby_bunnydu","DfL01eClagJ"],["keyring_godori","Dbag37mO8A6"]]:
   assert rid not in {'Dhh5S9IyJeX','DheSvEYgvz2'}
   go(page,U(rid),3200)
   assert user in page.locator('main').inner_text()
   like_post(page,user,rid)
   check_last(page,'likes','like_skip')

  for user in ['byeoldal.couple','mom_daily.log']:
   follow(page,user)
   check_last(page,'follows','follow_skip')

  go(page,'https://www.instagram.com/minho.mayhem.toons/reels/',3500)
  print('HEADER_END',page.inner_text('header').replace('\n',' | ')[:250])
 finally:
  print('COUNTS',json.dumps(counts),flush=True)

run('n0101_engage',fn)
