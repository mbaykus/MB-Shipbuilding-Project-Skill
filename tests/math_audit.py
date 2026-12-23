"""Independent numerical checks / Bağımsız sayısal kontroller."""
if not __debug__:
    raise RuntimeError("Run without -O / -O kullanmadan çalıştırın")
from pathlib import Path
from datetime import date,timedelta
from itertools import product
import sys,random,math
from fractions import Fraction as F
sys.path.insert(0,str(Path.cwd()))
from tools import cpm,progress,weight,claims,review
R=random.Random(321)
def close(a,b,d=2):
 assert abs(a-float(b))<=0.501*10**-d+1e-10,(a,b)
def network():
 base=cpm.read(Path('templates/planning/Schedule-Example.json'))
 kinds=['FS','SS','FF','SF']
 count=0
 for forms in product(kinds,repeat=3):
  for _ in range(8):
   ds=[R.randint(0,3) for _ in range(3)]
   lags=[R.randint(0,2) for _ in range(3)]
   rows=[dict(id=str(i),duration=x,title=str(i),predecessors=[]) for i,x in enumerate(ds)]
   arcs=list(zip([0,0,1],[1,2,2],forms,lags))
   for a,b,kind,lag in arcs:rows[b]['predecessors'].append(dict(id=str(a),type=kind,lag=lag))
   out=cpm.calculate(dict(base,items=rows))
   def legal(t):
    for a,b,k,lag in arcs:
     x=t[a]+(ds[a] if k[0]=='F' else 0)
     y=t[b]+(ds[b] if k[1]=='F' else 0)
     if y<x+lag:return False
    return True
   # A serial construction plus every lag bounds the minimum.
   bound=sum(ds)+sum(lags)
   feasible=[t for t in product(*(range(bound-d+1) for d in ds)) if legal(t)]
   end=lambda t:max(s+d for s,d in zip(t,ds))
   best=min(map(end,feasible))
   opt=[t for t in feasible if end(t)==best]
   assert best==out['workdays']
   es=[min(a) for a in zip(*opt)]
   for i,row in enumerate(out['activities']):
    ls=max(t[i] for t in opt)
    ff=max(j for j in range(best+1) if legal(es[:i]+[es[i]+j]+es[i+1:]) and es[i]+j+ds[i]<=best)
    assert [row[k] for k in ('ES','LS','total_float','free_float')]==[es[i],ls,ls-es[i],ff]
   count+=1
 print('CPM',count,'networks',count*3,'nodes. Optimal finish, ES, LS, TF, FF OK')
network()
for _ in range(1000):
 data=progress.read(Path('templates/planning/Progress-Example.json'))
 a=R.randint(1,99)
 p=e=pv=ev=ac=bac=0
 for row,w in zip(data['items'],(a,100-a)):
  n=R.randint(1,1000)
  x,y,b,c=R.randint(0,n),R.randint(0,n),R.randint(1,20000),R.randint(1,20000)
  row.update(total=n,accepted=x,planned=y,budget=b,actual_cost=c,weight_pct=w)
  p+=F(w*y,n);e+=F(w*x,n);pv+=F(b*y,n);ev+=F(b*x,n);ac+=c;bac+=b
 o=progress.progress(data,True)
 for k,y in [('planned_pct',p),('physical_pct',e),('variance_pp',e-p)]:close(o[k],y)
 for k,y in [('BAC',bac),('EV',ev),('PV',pv),('AC',ac),('CV',ev-ac),('SV',ev-pv)]:close(o['evm'][k],y)
 close(o['evm']['CPI'],ev/ac,4)
 if pv:close(o['evm']['SPI'],ev/pv,4)
 if ev:close(o['evm']['EAC_constant_CPI'],bac*ac/ev)
print('Physical and financial progress 1000 rational checks OK')
for _ in range(500):
 data=progress.read(Path('templates/planning/Weight-Example.json'))
 # Separate body inventory with exact integer moments.
 pieces=[(R.randint(1,150),[R.randint(-20,20) for _ in range(3)]) for _ in range(4)]
 for row,(mass,loc) in zip(data['changes'],pieces):
  row['mass']=mass
  if 'from' in row:row['from']=loc
  if 'to' in row:row['to']=[R.randint(-20,20) for _ in range(3)]
 m,data0=pieces[0];a,add=pieces[1];b,rem=pieces[2];c,rest=pieces[3]
 initial=m+b+c
 data['baseline'].update(mass=initial,cg=[round((m*x+b*y+c*z)/initial,9) for x,y,z in zip(data0,rem,rest)])
 o=weight.calculate(data)
 assert o['final_t']==m+a+c
 for actual,x,y,z in zip(o['final_m'],data['changes'][0]['to'],data['changes'][1]['to'],rest):
  close(actual,F(m*x+a*y+c*z,m+a+c),6)
print('Mass inventory and CG 500 cases OK')
for _ in range(600):
 start=date(2027,1,1)+timedelta(R.randrange(1000))
 n=R.randrange(1,61)
 for method in ('Include','Exclude'):
  row={'ID':'A','Trigger date':str(start),'Clause':'A','Notice days':str(n),'Counting':method}
  out=claims.notice(row,{},start)
  assert (out['calculated']-start).days==n-(method=='Include')
 row={'ID':'PO','ETA':str(start+timedelta(n)),'Inspection days':'3','Required on site':str(start+timedelta(30))}
 assert review.supply(row,start)['margin_days']==27-n
print('Notice dates 1200 and supply margins 600 cases OK')
