# -*- coding: utf-8 -*-
from n0101_base import *
from common import *

counts={'likes':0,'follows':0,'comments':0}
attempts={'likes':0,'follows':0,'comments':0}
limits={'likes':30,'follows':15,'comments':8}
last_action=None
LEDGER=os.path.join(BASE,'n0101_actions.jsonl')

def record(kind,**kw):
  row={'time':datetime.datetime.now().isoformat(timespec='seconds'),'kind':kind,**kw}
  print(json.dumps(row,ensure_ascii=False),flush=True)
  with open(LEDGER,'a',encoding='utf-8') as f:
    f.write(json.dumps(row,ensure_ascii=False)+'\n')

def before(page,kind=None):
  global last_action
  if last_action is not None:
    wait=random.uniform(16,30)
    remain=wait-(time.time()-last_action)
    if remain>0:
      print(f'PAUSE {remain:.1f}',flush=True)
      time.sleep(remain)
  guard(page)
  assert verify_account(page),'Account verification failed'

def begin(page,kind,**kw):
  guard(page)
  assert verify_account(page),'Account verification failed'
  assert attempts[kind]<limits[kind],f'Limit reached: {kind}'
  attempts[kind]+=1
  counts[kind]+=1
  record('attempt',action=kind,**kw)

def after():
  global last_action
  last_action=time.time()

def U(rid): return f'https://www.instagram.com/p/{rid}/'

def expand_marker(page, marker):
    # Expand only replies belonging to the relevant comment when possible.
    res=page.evaluate(r"""(marker)=>{
      const spans=[...document.querySelectorAll('main span')].filter(e=>(e.innerText||'').includes(marker));
      spans.sort((a,b)=>a.innerText.length-b.innerText.length);
      if(!spans.length)return 'NO_MARKER';
      let el=spans[0];
      for(let i=0;i<14&&el;i++){
        const bs=[...el.querySelectorAll('span,button,div[role=button]')].filter(x=>{
          const t=(x.innerText||'').trim();
          return t.length<30 && /답글.*보기|답글 모두 보기/.test(t) && !t.includes('숨기기');
        });
        if(bs.length){bs[bs.length-1].click();return 'EXPANDED';}
        const replies=[...el.querySelectorAll('span')].filter(x=>(x.innerText||'').trim()==='답글 달기' && x.childElementCount===0);
        if(i>2 && el.tagName==='LI') break;
        el=el.parentElement;
      }
      return 'NONE';
    }""",marker)
    page.wait_for_timeout(1200)
    return res

FIND=r"""([marker, action]) => {
 const spans=[...document.querySelectorAll('main span')].filter(e=>(e.innerText||'').includes(marker));
 spans.sort((a,b)=>a.innerText.length-b.innerText.length);
 if(!spans.length)return 'NO_SPAN';
 let el=spans[0];
 for(let i=0;i<14&&el;i++){
   const rs=[...el.querySelectorAll('button,span,div[role=button]')].filter(x=>(x.innerText||'').trim()==='답글 달기');
   if(rs.length){
     if(action==='reply'){rs[0].click();return 'CLICKED';}
     const ss=[...el.querySelectorAll('svg[aria-label="좋아요"],svg[aria-label="좋아요 취소"]')].filter(x=>{const r=x.getBoundingClientRect();return r.width>0&&r.width<20;});
     if(ss.length){
       const s=ss[0];
       if(s.getAttribute('aria-label')==='좋아요 취소')return 'ALREADY';
       s.scrollIntoView({block:'center'});
       const r=s.getBoundingClientRect();
       return [r.x+r.width/2,r.y+r.height/2];
     }
   }
   el=el.parentElement;
 }
 return 'NO_BTN';
}"""

def expand_all(page):
    for _ in range(4):
        loc=page.locator('main').get_by_text(re.compile(r'답글.*보기'))
        try:
            clicked=False
            for i in range(loc.count()):
                item=loc.nth(i)
                tx=item.inner_text(timeout=800).strip()
                if len(tx)<30 and '숨기기' not in tx and item.is_visible():
                    item.click(timeout=1500)
                    page.wait_for_timeout(1200)
                    clicked=True
                    break
            if not clicked: break
        except Exception:
            break

def present(page,text):
    return text in page.locator('main').inner_text()


def submit(page,box,text):
  val=box.input_value().strip()
  assert val.endswith(text),f'Mismatch {val!r}'
  choices=[
    page.locator('form').get_by_text('게시',exact=True),
    page.get_by_role('button',name='게시',exact=True),
    page.locator('div[role="button"]').filter(has_text=re.compile(r'^게시$'))
  ]
  found=[]
  for c in choices:
    for i in range(c.count()):
      try:
        it=c.nth(i)
        found.append({'tag':it.evaluate('(e)=>e.outerHTML.slice(0,300)'),'visible':it.is_visible()})
      except Exception: pass
    print('BUTTONS',len(found))
    for i in range(c.count()):
      it=c.nth(i)
      if it.is_visible():
        try:
          print('POST_BUTTON',it.evaluate('(e)=>e.outerHTML.slice(0,500)'))
        except Exception: pass
        it.click(timeout=5000)
        page.wait_for_timeout(6000)
        after()
        guard(page)
        return val
  raise RuntimeError('No visible post button')

def type_text(page,box,text):
  for ch in text:
    page.keyboard.type(ch)
    time.sleep(random.uniform(.03,.07))
  page.wait_for_timeout(1200)

def check_posted(page,url,text):
  if present(page,text): return True
  go(page,url,4500)
  expand_all(page)
  return present(page,text)

def reply(page,user,rid,marker,text,url=None):
  url=url or U(rid)
  go(page,url,4000)
  print('EXPAND',expand_marker(page,marker))
  if marker not in page.locator('main').inner_text():
    expand_all(page)
  if present(page,text):
    record('duplicate_skip',user=user,url=U(rid),text=text);return
  before(page)
  rc=page.evaluate(FIND,[marker,'reply'])
  if rc!='CLICKED':
    record('reply_failed',user=user,url=U(rid),text=text,reason=rc);return
  page.wait_for_timeout(1500)
  box=page.locator('textarea[aria-label*="댓글"],textarea[placeholder*="댓글"]').first
  pre=box.input_value()
  print('PREFILL',repr(pre))
  if '@'+user not in pre:
    record('reply_failed',user=user,url=U(rid),text=text,reason='Reply prefill missing: '+pre);return
  box.focus()
  page.keyboard.press('Control+End')
  type_text(page,box,text)
  guard(page)
  assert box.input_value().strip().endswith(text)
  begin(page,'comments',type='reply',user=user,url=U(rid),text=text)
  try:
    val=submit(page,box,text)
  finally:
    after()
  try: print('AFTER_SUBMIT_BOX',repr(box.input_value(timeout=2000)))
  except Exception: pass
  expand_all(page)
  ok=check_posted(page,url,text)
  record('comments' if ok else 'reply_failed',type='reply',user=user,url=U(rid),text=text,actual=val)
  if not ok:
    print('DIALOGS',page.locator('div[role="dialog"],div[role="alert"]').all_inner_texts())

def like_post(page,user,rid):
  if rid not in page.url: go(page,U(rid),3200)
  guard(page)
  js=r"""() => {
    const ss=[...document.querySelectorAll('main svg[aria-label="좋아요"],main svg[aria-label="좋아요 취소"],main svg[aria-label="취소"]')].filter(s=>s.getBoundingClientRect().width>=20);
    if(!ss.length)return 'NOT_FOUND';
    const s=ss[0];
    return s.getAttribute('aria-label')==='좋아요'?'READY':'ALREADY';
  }"""
  st=page.evaluate(js)
  if st!='READY':
    record('like_skip',user=user,url=U(rid),reason=st);return
  before(page)
  begin(page,'likes',type='post',user=user,url=U(rid))
  st=page.evaluate(js)
  if st!='READY':
    counts['likes']-=1; attempts['likes']-=1;return
  try:
    loc=page.evaluate(r"""() => {
      const s=[...document.querySelectorAll('main svg[aria-label="좋아요"]')].find(s=>s.getBoundingClientRect().width>=20);
      s.scrollIntoView({block:'center'});
      const r=s.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2];
    }""")
    page.mouse.click(loc[0],loc[1])
    page.wait_for_timeout(1800)
  finally: after()
  guard(page)
  ok=page.evaluate(js)=='ALREADY'
  record('likes' if ok else 'like_failed',type='post',user=user,url=U(rid))

def comment(page,user,rid,text):
  if rid not in page.url:go(page,U(rid),3200)
  guard(page)
  main=page.locator('main').inner_text()
  assert user in main,'Unexpected post author'
  if 'minho.mayhem.toons' in main or present(page,text):
    record('duplicate_skip',user=user,url=U(rid),text=text);return
  before(page)
  box=page.locator('textarea[aria-label*="댓글"],textarea[placeholder*="댓글"]').first
  box.click()
  page.wait_for_timeout(700)
  box=page.locator('textarea[aria-label*="댓글"],textarea[placeholder*="댓글"]').first
  assert box.input_value().strip()=='','Comment box not empty'
  type_text(page,box,text)
  assert box.input_value().strip()==text
  begin(page,'comments',type='comment',user=user,url=U(rid),text=text)
  try: submit(page,box,text)
  finally: after()
  ok=check_posted(page,U(rid),text)
  record('comments' if ok else 'comment_failed',type='comment',user=user,url=U(rid),text=text)

def follow(page,user):
  go(page,f'https://www.instagram.com/{user}/',3200)
  def find():
    bs=page.locator('header button, header [role="button"]')
    for i in range(bs.count()):
      try:
        t=bs.nth(i).inner_text(timeout=1000).strip()
        if t in ['팔로잉','요청됨']:return 'already',None
        if t in ['팔로우','맞팔로우']:return t,bs.nth(i)
      except Exception:pass
    return 'none',None
  st,btn=find()
  if btn is None:
    record('follow_skip',user=user,reason=st);return
  before(page)
  begin(page,'follows',user=user)
  try:
    st,btn=find()
    if btn is None:
      counts['follows']-=1;attempts['follows']-=1;return
    btn.click()
    page.wait_for_timeout(2500)
  finally: after()
  guard(page)
  state,_=find()
  record('follows' if state=='already' else 'follow_failed',user=user,previous=st)

