import math, random
from array import array

N=1000000

def recaman(N):
    s=array('q',[0])*(N+2); mv=bytearray(N+2)
    cap=1<<16; first=bytearray(cap); first[0]=1; prev=0
    for n in range(1,N+2):
        b=prev-n
        if b>0 and not first[b]: v=b; mv[n]=1
        else:
            v=prev+n; mv[n]=2
            if v>=cap:
                while v>=cap: cap*=2
                first.extend(bytes(cap-len(first)))
        first[v]=1; s[n]=v; prev=v
    return s,mv

def fake(N,seed):
    # Same step sizes (+-n) and the floor at zero, but NO memory of visited numbers.
    # Moves alternate; at random moments a triple add or a double subtract is forced.
    rnd=random.Random(seed)
    s=array('q',[0])*(N+2); mv=bytearray(N+2); prev=0; last=1; force=[]
    for n in range(1,N+2):
        if force: want=force.pop()
        else:
            want=1 if last==2 else 2
            if n>50 and rnd.random()<0.6/math.sqrt(n):
                if want==2: force=[2,2]            # this add plus two more
                else: force=[1] if rnd.random()<0.7 else [1,1]
        if want==1 and prev-n<=0: want=2; force=[]
        v=prev-n if want==1 else prev+n
        s[n]=v; mv[n]=want; prev=v; last=want
    return s,mv

def study(name,s,mv):
    pre=array('q',[0])*(N+3); acc=0
    for i in range(N+2):
        acc+=s[i]; pre[i+1]=acc
    def r(i):
        lo=max(0,i-30); hi=min(N+1,i+30)
        return s[i]-(pre[hi+1]-pre[lo])/(hi-lo+1)
    brk=[n for n in range(2,N+1) if mv[n]==mv[n-1]]
    bset=set(brk)
    cb=array('l',[0])*(N+4); c=0
    for n in range(N+3):
        c+=1 if n in bset else 0; cb[n+1]=c
    cnt=lambda lo,hi: cb[min(N+3,hi+1)]-cb[max(0,lo)]
    print("\n##### %s"%name)
    nS=sum(1 for n in range(1,N+1) if mv[n]==1)
    print("  subtract share %.5f ; double adds %d, double subtracts %d ; a(N)/N %.3f"%(nS/N,sum(1 for n in brk if mv[n]==2),sum(1 for n in brk if mv[n]==1),s[N]/N))
    # exact formula on clean points
    K=30/61; bad=0; ncl=0
    for t in range(62,N-40):
        if cnt(t-31,t+33)==0:
            ncl+=1
            if abs(r(t)-K*(t+0.5)*(1 if mv[t]==2 else -1))>1e-6: bad+=1
    print("  clean points %d ; formula exceptions %d"%(ncl,bad))
    # templates: isolated triple add (steps b,b+1,b+2 adds, b-1 subtract, b+3 subtract), nothing else within 45 steps
    ups=[]; dns=[]
    for b in range(1000,N-100):
        if mv[b]==2 and mv[b+1]==2 and mv[b+2]==2 and mv[b-1]==1 and mv[b+3]==1 and cnt(b-45,b)==0 and cnt(b+3,b+48)==0:
            ups.append(b)
        if mv[b]==1 and mv[b+1]==1 and mv[b-1]==2 and mv[b+2]==2 and cnt(b-45,b)==0 and cnt(b+2,b+47)==0:
            dns.append(b)
    def template(lst,offs,label):
        if not lst: print("  %s: none isolated"%label); return
        print("  %s (%d isolated events): mean of point/step, with largest spread across events"%(label,len(lst)))
        for o in offs:
            vals=[[r(b+o)/b,r(b+o+1)/b,r(b+o+2)/b] for b in lst]
            m=[sum(v[k] for v in vals)/len(vals) for k in range(3)]
            sd=max(math.sqrt(sum((v[k]-m[k])**2 for v in vals)/len(vals)) for k in range(3))
            print("     point %+d: (%+.3f, %+.3f, %+.3f)  spread %.4f"%(o,m[0],m[1],m[2],sd))
    template(ups,(-3,-2,-1,0,1,2),"UP break template")
    template(dns,(-3,-2,-1,0,1),"DOWN break (double subtract) template")
    # angle of off-plane break points around the spike axis
    e1=(1/math.sqrt(3),-1/math.sqrt(3),1/math.sqrt(3)); e2=(1/math.sqrt(6),2/math.sqrt(6),1/math.sqrt(6)); e3=(-1/math.sqrt(2),0,1/math.sqrt(2))
    dot=lambda a,b:a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
    for lst,label in ((ups,"UP"),(dns,"DOWN")):
        if not lst: continue
        th=[]
        for b in lst:
            p=(r(b-1),r(b),r(b+1))
            th.append(math.degrees(math.atan2(dot(p,e3),dot(p,e2))))
        m=sum(th)/len(th); sd=math.sqrt(sum((x-m)**2 for x in th)/len(th))
        early=[x for x,b in zip(th,lst) if b<N//10]; late=[x for x,b in zip(th,lst) if b>=N//2]
        print("  angle around the spike axis of the first off-plane point, %s breaks: mean %.2f deg, spread %.2f ; early events %.2f, late events %.2f"%(label,m,sd,sum(early)/max(len(early),1),sum(late)/max(len(late),1)))
    return r

s,mv=recaman(N)
r=study("REAL sequence",s,mv)
# newest point is the farthest so far?
rec=0; best=0.0; tot=0
for t in range(100,598):
    d=math.sqrt(r(t)**2+r(t+1)**2+r(t+2)**2)
    tot+=1
    if d>best: best=d; rec+=1
print("  first 600 terms: steps 100-597 where the newest point is the farthest from the centre so far: %d of %d"%(rec,tot))
T=600
pre=[0]
for i in range(T): pre.append(pre[-1]+s[i])
rr=[s[i]-(pre[min(T-1,i+30)+1]-pre[max(0,i-30)])/(min(T-1,i+30)-max(0,i-30)+1) for i in range(T)]
d=[math.sqrt(rr[t]**2+rr[t+1]**2+rr[t+2]**2) for t in range(T-2)]
order=sorted(range(T-2),key=lambda t:-d[t])
print("  tool data (600 terms): the last point (step 597) ranks #%d of 598 by distance from the residual zero ; farthest five steps: %s"%(order.index(597)+1,order[:5]))
print("  where is a(0)=0 plotted? point for step 0 is at distance %.1f raw units from the centre ; the largest distance is %.1f"%(d[0],d[order[0]]))

for seed in (1,2):
    s2,mv2=fake(N,seed)
    study("RULE-FREE sequence, seed %d (same +-n steps and floor, random double moves, no visited set)"%seed,s2,mv2)
