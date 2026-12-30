//2027 교대근무 달력 — 순서와 하루만 고르면 1년치 계산
const Y=2027,DAY=864e5,U=(m,d,y=Y)=>Date.UTC(y,m-1,d),J1=U(1,1),MON=U(1,4);
const HOL={'1-1':'신정','2-6':'설날 연휴','2-7':'설날','2-8':'설날 연휴','2-9':'대체공휴일','3-1':'삼일절','5-1':'노동절','5-3':'대체공휴일','5-5':'어린이날','5-13':'부처님오신날','6-6':'현충일','7-17':'제헌절','7-19':'대체공휴일','8-15':'광복절','8-16':'대체공휴일','9-14':'추석 연휴','9-15':'추석','9-16':'추석 연휴','10-3':'개천절','10-4':'대체공휴일','10-9':'한글날','10-11':'대체공휴일','12-25':'성탄절','12-27':'대체공휴일'};
const NAME={주:'주간',오:'오후',야:'야간',당:'당직',비:'비번',휴:'휴무'},WORK='주오야당';
const PATS={A:['4조2교대','주주야야비휴휴휴'],B:['4조2교대','주야비휴'],C:['3조2교대','주주야야비휴'],D:['4조3교대','주주오오야야휴휴'],E:['3조3교대','주오야',1],F:['2조2교대','주야',1],G:['24시간 당직','당비휴']};
const mod=(a,n)=>((a%n)+n)%n,wd=t=>new Date(t).getUTCDay(),week=t=>Math.floor((t-MON)/DAY/7);
const seqOf=s=>s.p==='X'?s.q:PATS[s.p][1],weekly=s=>s.p!=='X'&&!!PATS[s.p][2];
function shift(s,t){const q=seqOf(s);if(!q)return '';if(weekly(s))return [0,6].includes(wd(t))?'휴':q[mod(week(t)+s.o,q.length)];return q[mod((t-J1)/DAY+s.o,q.length)]}
function offset(s,t,i){return mod(i-(weekly(s)?week(t):(t-J1)/DAY),seqOf(s).length)}
const days=()=>Array.from({length:365},(_,i)=>J1+i*DAY);
const key=t=>{const d=new Date(t);return d.getUTCMonth()+1+'-'+d.getUTCDate()};
function count(s){const c={},r={off:0};for(const t of days()){const k=shift(s,t);c[k]=(c[k]||0)+1;if(WORK.includes(k)&&([0,6].includes(wd(t))||HOL[key(t)]))r.off++}return [c,r.off]}
function ics(s,all){const p=n=>String(n).padStart(2,'0'),f=t=>{const d=new Date(t);return d.getUTCFullYear()+p(d.getUTCMonth()+1)+p(d.getUTCDate())};
 const L=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Bamnat//Shift 2027//KO','X-WR-CALNAME:2027 근무'];
 for(const t of days()){const k=shift(s,t);if(!all&&!WORK.includes(k))continue;L.push('BEGIN:VEVENT','UID:bamnat-'+f(t)+'@bamnat','DTSTAMP:20270101T000000Z','DTSTART;VALUE=DATE:'+f(t),'DTEND;VALUE=DATE:'+f(t+DAY),'SUMMARY:'+NAME[k],'TRANSP:TRANSPARENT','END:VEVENT')}
 return L.concat('END:VCALENDAR','').join('\r\n')}
if(typeof module!=='undefined')module.exports={shift,offset,count,ics,PATS,J1,DAY,U};

if(typeof document!=='undefined'){
const $=q=>document.querySelector(q),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const now=new Date(),local=U(now.getMonth()+1,now.getDate(),now.getFullYear());
const u=new URLSearchParams(location.search),S={p:document.body.dataset.p||'A',q:'',o:null,t:local};
if(PATS[u.get('p')]||u.get('p')==='X')S.p=u.get('p');
if(S.p==='X')S.q=[...(u.get('q')||'')].filter(c=>NAME[c]).slice(0,42).join('');
if(/^\d+$/.test(u.get('o')||'')&&seqOf(S))S.o=+u.get('o')%seqOf(S).length;
const iso=t=>new Date(t).toISOString().slice(0,10);
function draw(){
 const P=$('#pats');P.replaceChildren();
 for(const k of [...Object.keys(PATS),'X']){const b=el('button','pt',k==='X'?'직접 만들기':PATS[k][0]);b.type='button';b.append(el('small','',k==='X'?'우리 회사 순서대로':PATS[k][2]?'한 주씩 '+[...PATS[k][1]].join('→')+', 주말 휴무':[...PATS[k][1]].join(' ')));b.setAttribute('aria-pressed',S.p===k);b.onclick=()=>{S.p=k;S.o=null;draw()};P.append(b)}
 $('#own').hidden=S.p!=='X';$('#seq').textContent=S.q?[...S.q].join(' '):'아래 버튼을 순서대로 누르세요';
 const q=seqOf(S);$('#pick').hidden=!q;$('#date').value=iso(S.t);
 $('#ask').textContent=weekly(S)?'이 날이 있는 주는 무슨 근무예요?':'이 날은 순서 중 어디예요?';
 const st=$('#strip');st.replaceChildren();[...q].forEach((c,i)=>{const b=el('button','s '+c,NAME[c]);b.type='button';b.setAttribute('aria-pressed',S.o!=null&&offset(S,S.t,i)===S.o);b.onclick=()=>{S.o=offset(S,S.t,i);draw()};st.append(b)});
 const ok=q&&S.o!=null;$('#out').hidden=!ok;if(!ok)return;
 const r=new URLSearchParams({p:S.p,...(S.p==='X'?{q:S.q}:{}),o:S.o});history.replaceState(null,'','?'+r);
 const [c,off]=count(S),sm=$('#sum');sm.replaceChildren();for(const k of Object.keys(NAME))if(c[k]){const x=el('span'),b=el('b',k,NAME[k]);x.append(b,c[k]+'일');sm.append(x)}
 $('#off').textContent='토·일·공휴일에 일하는 날은 1년에 '+off+'일이에요.';
 const y=$('#year');y.replaceChildren();for(let m=1;m<=12;m++){const box=el('div','m');box.append(el('h3','',m+'월'));const g=el('div','g');for(const w of '일월화수목금토')g.append(el('i','',w));const a=U(m,1);for(let i=0;i<wd(a);i++)g.append(el('span'));
  for(let t=a;new Date(t).getUTCMonth()===m-1;t+=DAY){const k=shift(S,t),h=HOL[key(t)],d=el('div','d '+k+(h||wd(t)===0?' r':wd(t)===6?' t':''));d.append(el('u','',new Date(t).getUTCDate()),el('b','',k));d.title=m+'월 '+new Date(t).getUTCDate()+'일 '+NAME[k]+(h?' · '+h:'');g.append(d)}box.append(g);y.append(box)}
 const f=S.p==='X'?'H1':S.p+(S.o+1);$('#trial').href=ROOT+'trial/'+f+'.pdf';$('#trial').download='2027 밤낮 플래너 1월 체험판 '+f+'.pdf';
 $('#fit').textContent=S.p==='X'?'직접 만든 순서는 근무가 미리 찍힌 파일이 없어서, 날짜마다 표시하는 파일(H1)로 받아요.':'이 근무와 똑같은 플래너 파일은 '+f+'예요. 1월 한 달을 무료로 써 보세요.';
}
const ROOT=document.body.dataset.root||'',save=(blob,n)=>{const a=el('a');a.href=URL.createObjectURL(blob);a.download=n;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)};
$('#date').onchange=e=>{const v=e.target.value.split('-').map(Number);if(v[0]){S.t=U(v[1],v[2],v[0]);S.o=null;draw()}};
for(const k of Object.keys(NAME)){const b=el('button','s '+k,NAME[k]);b.type='button';b.onclick=()=>{if(S.q.length<42){S.q+=k;S.o=null;draw()}};$('#keys').append(b)}
$('#undo').onclick=()=>{S.q=S.q.slice(0,-1);S.o=null;draw()};
$('#print').onclick=()=>print();
$('#ics').onclick=()=>save(new Blob([ics(S,$('#all').checked)],{type:'text/calendar'}),'2027_근무.ics');
$('#share').onclick=async()=>{const d={title:'2027 근무 달력',url:location.href};try{if(navigator.share)await navigator.share(d);else{await navigator.clipboard.writeText(d.url);$('#share').textContent='주소를 복사했어요'}}catch{}};
$('#png').onclick=async()=>{try{await Promise.all(['500','600','700','800'].map(w=>document.fonts.load(w+' 20px Pretendard','2027 근무 달력 월일화수목금토주오야비휴당직접만든순서빨간점은공휴밤낮스튜디')))}catch{}const CS={주:['#f0a63a','#1e2430'],오:['#2f7f76','#fff'],야:['#2b3560','#fff'],당:['#a84732','#fff'],비:['#aeb6c8','#1e2430'],휴:['#d9e8da','#25502f']},W=1500,H=1960,v=el('canvas');v.width=W;v.height=H;const x=v.getContext('2d'),F=(w,s)=>x.font=w+' '+s+'px Pretendard,"Apple SD Gothic Neo","Malgun Gothic",sans-serif';
 x.fillStyle='#fff';x.fillRect(0,0,W,H);x.fillStyle='#1e2430';F(800,58);x.fillText('2027 근무 달력',60,100);F(500,28);x.fillStyle='#5d6678';x.fillText((S.p==='X'?'직접 만든 순서':PATS[S.p][0])+' · '+[...seqOf(S)].join(' '),60,146);
 for(let m=1;m<=12;m++){const X=60+((m-1)%3)*470,T=200+Math.floor((m-1)/3)*430,g=62;x.textAlign='left';F(700,30);x.fillStyle='#1e2430';x.fillText(m+'월',X,T+28);x.textAlign='center';F(500,18);[...'일월화수목금토'].forEach((w,i)=>{x.fillStyle=i?i===6?'#3558b8':'#5d6678':'#c23b3b';x.fillText(w,X+i*g+29,T+60)});
  const a=U(m,1);for(let t=a;new Date(t).getUTCMonth()===m-1;t+=DAY){const n=new Date(t).getUTCDate(),i=wd(a)+n-1,k=shift(S,t),cx=X+(i%7)*g,cy=T+72+Math.floor(i/7)*56;x.fillStyle=CS[k][0];x.beginPath();x.roundRect(cx,cy,58,51,8);x.fill();x.fillStyle=CS[k][1];F(700,20);x.fillText(n,cx+29,cy+23);F(600,16);x.fillText(k,cx+29,cy+43);if(HOL[key(t)]){x.fillStyle='#c23b3b';x.beginPath();x.arc(cx+50,cy+9,5,0,7);x.fill()}}}
 x.textAlign='left';F(500,22);x.fillStyle='#5d6678';x.fillText('빨간 점은 공휴일 · 밤낮 스튜디오 jovver-lit.github.io/bamnat',60,H-34);v.toBlob(b=>save(b,'2027_근무달력.png'))};
draw();
}
