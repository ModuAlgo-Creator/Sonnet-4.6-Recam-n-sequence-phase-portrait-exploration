import sys
from array import array

NMAX=1<<int(sys.argv[1]) if len(sys.argv)>1 else 1<<24
K1=1000; K2=10000; KF=20000

cap=1<<20
vis=bytearray(cap); vis[0]=1
f=array('q',[-1])*(KF+1); f[0]=0
prev=0
tgt1=tgt2=hit1=hit2=0
omin=10**18; deep100=0; deep1000=0
last1=last2=0
late=[]          # late first visits of small numbers: (n, k, previous two moves)
m1=m2=0          # previous move, the one before (1=S, 2=A)
nextpow=128; lo=64
rows=[]
for n in range(1,NMAX+1):
    b=prev-n
    if b>0:
        if b<=K2:
            tgt2+=1
            if b<=K1: tgt1+=1
        if not vis[b]:
            v=b; mv=1
            if b<=KF:
                f[b]=n
                if b<=K2:
                    hit2+=1
                    if b<=K1: hit1+=1
                if n>=20*b and len(late)<400: late.append((n,b,m1,m2))
        else:
            v=prev+n; mv=2
    else:
        v=prev+n; mv=2
    if mv==2:
        if v>=cap:
            while v>=cap: cap*=2
            vis.extend(bytes(cap-len(vis)))
        if v<=KF and not vis[v]: f[v]=n
    vis[v]=1
    if v<omin: omin=v
    if v*100<=n:
        deep100+=1
        if v*1000<=n: deep1000+=1
    if v<=K2:
        last2=n
        if v<=K1: last1=n
    m2=m1; m1=mv; prev=v
    if n+1==nextpow:
        rows.append((lo,nextpow,tgt1,hit1,tgt2,hit2,omin,deep100,deep1000))
        tgt1=tgt2=hit1=hit2=0; omin=10**18; deep100=deep1000=0
        lo=nextpow; nextpow*=2

print("=== J1. By doubling range of n: how often the sequence AIMS at a small number (its subtract target a(n-1)-n is small and positive)")
print("  range | targets in 1..1000 (new numbers actually landed on) | targets in 1..10000 (landed) | lowest value | steps with a(n) <= n/100 | <= n/1000")
for lo_,hi_,t1,h1,t2,h2,mn,d1,d2 in rows:
    if lo_>=1024:
        print("  [%d,%d): %d (%d) | %d (%d) | %d | %d | %d"%(lo_,hi_,t1,h1,t2,h2,mn,d1,d2))
print("  last step at which the sequence stood on a number <= 1000: %d ; <= 10000: %d   (run length %d)"%(last1,last2,NMAX))

print("\n=== J2. The deadline test: number k versus the step at which k was first visited")
for K in (1000,5000,20000):
    c=[0]*6; never=[]
    for k in range(1,K+1):
        s=f[k]
        if s<0: c[5]+=1; never.append(k)
        elif s<=k: c[0]+=1
        elif s<=10*k: c[1]+=1
        elif s<=100*k: c[2]+=1
        elif s<=1000*k: c[3]+=1
        else: c[4]+=1
    print("  k = 1..%d: first visited at a step <= k: %d ; between k and 10k: %d ; 10k to 100k: %d ; 100k to 1000k: %d ; beyond 1000k: %d ; not visited in %d steps: %d %s"%(K,c[0],c[1],c[2],c[3],c[4],NMAX,c[5],never[:12]))
worst=sorted(((f[k]/k,k,f[k]) for k in range(1,KF+1) if f[k]>0),reverse=True)[:12]
print("  the latest visits relative to the number's size (number, step, step/number):")
print("   "+" ; ".join("%d at step %d (x%.0f)"%(k,s,r) for r,k,s in worst))

print("\n=== J3. How the late small numbers were reached (number, step, and the two moves before the landing subtract)")
name={0:'-',1:'S',2:'A'}
big=sorted(late,key=lambda t:-t[0]/t[1])[:16]
for n,k,a1,a2 in big:
    print("  %d first visited at step %d, by one subtract from %d ; the two moves before: %s then %s"%(k,n,k+n,name[a2],name[a1]))
pat={}
for n,k,a1,a2 in late: pat[name[a2]+name[a1]]=pat.get(name[a2]+name[a1],0)+1
print("  of %d late first visits (step at least 20 times the number): moves just before the landing subtract:"%len(late),pat)
