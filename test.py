#플래너 만든 코드(gen.py)와 365일 대조
import re,json,subprocess,sys
from datetime import date,timedelta
src=open(sys.argv[1],encoding='utf-8').read(); ns={'date':date,'timedelta':timedelta,'Y':2027,'S2':{},'S3':{},'S1':{}}
exec(src[src.index('PATS = {'):src.index("CIR = ")],ns); exec(src[src.index('def shift_fn'):src.index('def variants')],ns)
hol=eval(re.search(r'HOL = (\{.*?\})\n',src,re.S)[1])
js=json.loads(subprocess.check_output(['node.exe' if __import__('shutil').which('node.exe') else 'node','-e','''const a=require("./docs/app.js"),r={};for(const p in a.PATS)for(let o=0;o<a.PATS[p][1].length;o++){const s={p,o,q:""};r[p+o]=Array.from({length:365},(_,i)=>a.shift(s,a.J1+i*a.DAY)).join("");for(const d of [-1,0,40,200])for(let i=0;i<a.PATS[p][1].length;i++){const t=a.J1+d*a.DAY,z=a.offset(s,t,i),w=new Date(t).getUTCDay();if(!(a.PATS[p][2]&&(w==0||w==6))&&a.shift({p,o:z,q:""},t)!==a.PATS[p][1][i])throw p+i}}r.ics=(a.ics({p:"A",o:0},true).match(/BEGIN:VEVENT/g)||[]).length;r.hol=require("fs").readFileSync("./docs/app.js","utf8").match(/HOL=(\\{.*?\\})/)[1];console.log(JSON.stringify(r))''']))
bad=0;n=0
for k in ns['PATS']:
    if k=='H': continue
    for o in range(len(ns['PATS'][k][1])):
        f=ns['shift_fn'](k,o); bad+=''.join(f(date(2027,1,1)+timedelta(i)) for i in range(365))!=js[k+str(o)]; n+=1
h=dict(re.findall(r"'(\d+-\d+)':'(.*?)'",js['hol'])); print(n,'가지 비교, 다른 것',bad,'| 공휴일 같음',h=={f'{a}-{b}':v for (a,b),v in hol.items()},'| ics 일정',js['ics'])
