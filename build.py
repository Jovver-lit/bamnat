#페이지 만들기: python3 build.py → docs/
import json, html, os
from datetime import date, timedelta
BASE='https://jovver-lit.github.io/bamnat/'; SHOP='https://www.groble.im/products/mCMZrA'
NAME={'주':'주간','오':'오후','야':'야간','당':'당직','비':'비번','휴':'휴무'}; J1=date(2027,1,1); MON=date(2027,1,4)
P={'A':('4조2교대','주주야야비휴휴휴',0,'4on4off','네 조가 하루를 12시간씩 둘로 나눠 맡아요. 이 순서는 주간 이틀, 야간 이틀을 일하고 비번과 휴무로 나흘을 쉬어요.'),
'B':('4조2교대','주야비휴',0,'4jo2gyodae','네 조가 하루를 12시간씩 둘로 나눠 맡아요. 주간, 야간, 비번, 휴무가 나흘마다 돌아와요.'),
'C':('3조2교대','주주야야비휴',0,'3jo2gyodae','세 조가 하루를 12시간씩 둘로 나눠 맡아요. 주간 이틀, 야간 이틀 뒤에 비번과 휴무가 와요.'),
'D':('4조3교대','주주오오야야휴휴',0,'4jo3gyodae','네 조가 하루를 8시간씩 셋으로 나눠 맡아요. 주간, 오후, 야간을 이틀씩 하고 이틀을 쉬어요.'),
'E':('3조3교대','주오야',1,'3jo3gyodae','세 조가 한 주씩 주간, 오후, 야간을 돌아가며 맡고 주말에 쉬어요.'),
'F':('2조2교대','주야',1,'2jo2gyodae','두 조가 한 주씩 주간과 야간을 바꾸고 주말에 쉬어요.'),
'G':('24시간 당직','당비휴',0,'dangbihyu','하루를 꼬박 일하고 비번, 휴무로 이틀을 쉬어요. 당비휴, 또는 3교대 당직이라고도 불러요.')}
def sh(k,o,d):
    _,q,w,*_=P[k]
    if w: return '휴' if d.weekday()>=5 else q[((d-MON).days//7+o)%len(q)]
    return q[((d-J1).days+o)%len(q)]
chip=lambda c:f'<span class="{c}">{c}</span>'
def table(k):
    ds=[J1+timedelta(i) for i in range(14)]; n=len(P[k][1]); r=''
    for o in range(n):
        yr=[sh(k,o,J1+timedelta(i)) for i in range(365)]; w=sum(c in '주오야당' for c in yr)
        r+=f'<tr><td><a href="?p={k}&amp;o={o}">{k}{o+1}</a></td>'+''.join(f'<td>{chip(sh(k,o,d))}</td>' for d in ds)+f'<td>{w}일</td></tr>'
    return '<div class="scroll"><table><tr><th>순서</th>'+''.join(f'<th>1/{d.day}</th>' for d in ds)+f'<th>1년 근무</th></tr>{r}</table></div>'
def label(k): return P[k][0]+(' ('+P[k][1]+')' if k in 'AB' else '')
FAQ=[('1월 1일 근무를 몰라도 되나요?','네. 근무를 아는 아무 날짜나 고르고, 그날의 근무를 누르면 1년치가 계산돼요.'),
('우리 회사는 순서가 달라요.','‘직접 만들기’를 누르고 근무를 순서대로 입력하세요. 42일까지 넣을 수 있어요.'),
('간호사 3교대도 되나요?','매달 근무표가 새로 나오는 근무는 미리 계산할 수 없어요. 플래너에는 날짜마다 직접 표시하는 파일이 들어 있어요.'),
('공휴일은 어디 기준인가요?','2027년 월력요항 기준이에요. 이후에 새로 정해지는 임시공휴일은 들어 있지 않아요.'),
('휴대폰 캘린더에 넣을 수 있나요?','‘캘린더 파일 받기’로 받은 .ics 파일을 캘린더 앱에서 열면 돼요. 기기와 앱에 따라 바로 열리지 않을 수 있어요.')]
def page(k):
    root='../' if k else ''; url=BASE+(P[k][3]+'/' if k else '')
    t=f'2027 {label(k)} 근무표 달력 | 1년치 자동 계산' if k else '2027 교대근무 달력 만들기 | 4조2교대·4조3교대·3조2교대 근무표'
    h=f'2027 {label(k)} 근무 달력' if k else '2027 교대근무 달력 만들기'
    lead='근무 하루만 누르면 1년치 근무표가 나와요. 무료이고 가입이 없어요.'
    desc=(P[k][4]+' ' if k else '4조2교대, 4조3교대, 3조2교대, 3조3교대, 당비휴까지. ')+'근무 하루만 고르면 2027년 1년치 달력을 이미지, 캘린더 파일, 인쇄로 받을 수 있어요.'
    if k: body=f'<h2>{label(k)} 2027년 1월 근무표</h2><p>{P[k][4]}</p><p>조 이름과 시작 날짜는 회사마다 달라요. 1월 1일부터 내 근무와 똑같은 줄을 찾아 누르세요.</p>{table(k)}'
    else: body='<h2>근무 순서별로 보기</h2>'+''.join(f'<h3><a href="{P[x][3]}/">2027 {label(x)} 근무표</a></h3><p>{P[x][4]}</p>' for x in P)
    faq=''.join(f'<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>' for q,a in FAQ)
    ld=json.dumps([{'@context':'https://schema.org','@type':'WebApplication','name':h,'url':url,'applicationCategory':'UtilitiesApplication','operatingSystem':'Any','inLanguage':'ko','offers':{'@type':'Offer','price':'0','priceCurrency':'KRW'}},
     {'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in FAQ]}],ensure_ascii=False)
    others=''.join(f'<a href="{root}{P[x][3]}/">{label(x)}</a>' for x in P if x!=k)
    return f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{h}"><meta property="og:description" content="{lead}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}img/og.jpg">
<link rel="icon" href="{root}img/icon.png"><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/static/pretendard.css"><link rel="stylesheet" href="{root}style.css">
<script type="application/ld+json">{ld}</script></head><body data-root="{root}" data-p="{k or 'A'}">
<header><div class="b">{'<a href="../">밤낮 스튜디오 · 모든 근무 순서</a>' if k else ''}<h1>{h}</h1><p>{lead}</p></div></header><main>
<section><div class="nop"><p class="q">1. 근무 순서를 고르세요</p><div class="row" id="pats"></div>
<div id="own" class="box" hidden><p class="q" style="margin-top:0">우리 회사 순서</p><p id="seq"></p><div class="row" id="keys"></div><div class="row" style="margin-top:8px"><button type="button" id="undo">하나 지우기</button></div></div>
<div id="pick"><p class="q"><label for="date">2. 근무를 아는 날짜</label></p><input type="date" id="date"><p class="q" id="ask"></p><div class="row" id="strip"></div></div></div>
<div id="out" hidden><div class="box"><div class="sum" id="sum"></div><p id="off" style="margin:10px 0 0"></p></div>
<div class="row nop"><button type="button" class="main" id="png">이미지로 저장</button><button type="button" id="ics">캘린더 파일 받기</button><button type="button" id="print">인쇄</button><button type="button" id="share">조원에게 공유</button><label class="row"><input type="checkbox" id="all"> 캘린더에 쉬는 날도 넣기</label></div>
<div class="box nop"><b id="fit"></b><div class="row" style="margin-top:10px"><a class="btn buy" id="trial" href="{root}trial/A1.pdf">1월 플래너 무료로 받기 (PDF)</a></div></div>
<div class="year" id="year"></div></div></section>
<div class="promo"><div class="in"><img src="{root}img/planner.jpg" alt="1월 달력에 주간, 야간, 비번, 휴무가 미리 찍혀 있는 2027 밤낮 플래너" width="1000" height="750" loading="lazy"><div><h2>이 근무가 1년치 찍혀 있는 필기 앱용 플래너</h2><ul><li>월간, 주간, 하루 365장에 내 근무가 이미 들어 있어요.</li><li>야간 날은 하루 페이지가 14시부터 시작해요.</li><li>연장·특근을 적어 급여명세서와 맞춰 보는 정산 페이지, 수면 페이지가 매달 있어요.</li><li>굿노트, 노타빌리티, 삼성노트처럼 PDF를 여는 앱에서 써요.</li></ul><div class="row"><a class="btn main" href="{SHOP}" rel="noopener">전체 플래너 보기 · 7,900원</a></div><p style="margin-top:10px;color:var(--mute);font-size:14px">저희가 만들어 파는 상품이에요. 먼저 위에서 무료 1월 파일로 내 앱에서 잘 열리는지 확인해 주세요.</p></div></div></div>
<section class="txt">{body}<h2 style="margin-top:34px">자주 묻는 질문</h2>{faq}<h2 style="margin-top:34px">다른 근무 순서</h2><nav class="o">{others}</nav></section></main>
<footer>밤낮 스튜디오 · 교대근무자를 위한 기록 도구 · AI를 활용해 만들었어요. 입력한 내용은 서버로 보내지 않아요.</footer>
<script src="{root}app.js"></script></body></html>'''
if __name__=='__main__':
    for k in [None,*P]:
        d='docs/'+(P[k][3]+'/' if k else ''); os.makedirs(d,exist_ok=True); open(d+'index.html','w',encoding='utf-8').write(page(k))
    us=[BASE]+[BASE+P[k][3]+'/' for k in P]
    open('docs/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{u}</loc><lastmod>{date.today()}</lastmod></url>' for u in us)+'</urlset>\n')
    open('docs/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n'); open('docs/.nojekyll','w').write('')
    print(len(us),'쪽')
