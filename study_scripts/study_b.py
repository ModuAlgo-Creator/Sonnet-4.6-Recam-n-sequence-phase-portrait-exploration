import sys, math
from array import array
from collections import Counter

NMAX=int(float(sys.argv[1])) if len(sys.argv)>1 else 1000000
DEEP=(len(sys.argv)<3)   # residual/era analysis only when no 2nd arg
CHECK=[c for c in (600,10000,100000,1000000,10000000) if c<=NMAX]

s=array('q',[0])*(NMAX+1)
mv=bytearray(NMAX+1)        # 1=S 2=A
cap=1<<16
first=bytearray(cap)        # 0 unvisited, 1 first reached by S, 2 by A, 3 start
first[0]=3
nS=nA=0; wS=wA=0
rev=0; rev_onS=0; rev_onA=0
floorA=0; hitA=0
AA=SS=0
aaFloor=0; aaHit=0
runA=Counter(); runS=Counter()
cur=0; curlen=0
maxratio=0.0; maxratio_n=0
missing=1
ss_alt=[]   # altitude a(n-1)/n just before the 2nd subtract of a pair (sampled)
ssMinAlt=1e18
revflag=bytearray(NMAX+1)
print("=== B1. Counts at checkpoints (terms a(0)..a(N), i.e. N steps)")
prev=0
for n in range(1,NMAX+1):
    b=prev-n
    if b>0 and not first[b]:
        v=b; m=1; nS+=1; wS+=n
        first[v]=1
    else:
        v=prev+n; m=2; nA+=1; wA+=n
        if b<=0: floorA+=1; c=0
        else: hitA+=1; c=1
        if v>=cap:
            while v>=cap: cap*=2
            first.extend(bytes(cap-len(first)))
        f=first[v]
        if f:
            rev+=1; revflag[n]=1
            if f==1: rev_onS+=1
            else: rev_onA+=1
        else:
            first[v]=2
    if m==cur:
        curlen+=1
        if m==2:
            AA+=1
            if c==0: aaFloor+=1
            else: aaHit+=1
        else:
            SS+=1
            r=prev/n
            if r<ssMinAlt: ssMinAlt=r
    else:
        if cur==2: runA[curlen]+=1
        elif cur==1: runS[curlen]+=1
        cur=m; curlen=1
    s[n]=v; mv[n]=m; prev=v
    r=v/n
    if r>maxratio: maxratio=r; maxratio_n=n
    if n in CHECK:
        while missing<cap and first[missing]: missing+=1
        tri=n*(n+1)//2
        print("\n-- N=%d"%n)
        print("  subtracts %d  adds %d  (S share %.6f) ; step-weighted S share %.8f ; a(N)=%d ; a(N)/N=%.3f ; a(N)/N^2=%.2e"%(nS,nA,nS/n,wS/tri,v,v/n,v/n/n))
        print("  identity check: sum(adds)-sum(subs)=%d equals a(N): %s ; weighted share = 1/2 - a(N)/(N(N+1)) = %.8f"%(wA-wS,wA-wS==v,0.5-v/(n*(n+1))))
        print("  adds that land on a visited number: %d (%.1f%% of adds) ; of those, landing on a number first reached by a SUBTRACT: %d (%.1f%%), by an ADD: %d"%(rev,100*rev/nA,rev_onS,100*rev_onS/max(rev,1),rev_onA))
        print("  why each add happened: floor (target <= 0) %d (%.1f%%) ; target already visited %d (%.1f%%)"%(floorA,100*floorA/nA,hitA,100*hitA/nA))
        print("  double moves: AA pairs %d  SS pairs %d  (AA-SS=%d ; adds-subs=%d)"%(AA,SS,AA-SS,nA-nS))
        print("  second add of an AA pair caused by: floor %d, visited target %d"%(aaFloor,aaHit))
        print("  lowest altitude a(n-1)/n at which a second subtract ever happened: %.3f"%ssMinAlt)
        print("  add-run lengths:", dict(sorted(runA.items())))
        print("  subtract-run lengths:", dict(sorted(runS.items())))
        print("  max a(n)/n so far: %.3f at n=%d ; smallest positive integer not yet visited: %d"%(maxratio,maxratio_n,missing))
        sys.stdout.flush()

if not DEEP: sys.exit()

N=NMAX
# break events: maximal clusters of positions n with mv[n]==mv[n-1]
print("\n=== B2. Break events and spacing by era")
brk=bytearray(N+3)
events=[]  # (start, kind, length_of_run)
n=2
while n<=N:
    if mv[n]==mv[n-1]:
        st=n-1; k=mv[n]
        e=n
        while e+1<=N and mv[e+1]==k: e+=1
        for j in range(n,e+1): brk[j]=1
        events.append((st,k,e-st+1))
        n=e+1
    else: n+=1
eras=[(1,600),(600,10000),(10000,100000),(100000,1000000)]
eras=[e for e in eras if e[1]<=N]
for lo,hi in eras:
    ev=[e for e in events if lo<=e[0]<hi]
    up=[e for e in ev if e[1]==2]; dn=[e for e in ev if e[1]==1]
    gaps=sorted(b[0]-a[0] for a,b in zip(ev,ev[1:]))
    med=gaps[len(gaps)//2] if gaps else 0
    mean=sum(gaps)/len(gaps) if gaps else 0
    # fraction of steps within 30 of a break position
    near=0; last=-10**9; nxt_i=0
    pos=[j for j in range(max(lo-40,2),min(hi+40,N+1)) if brk[j]]
    pi=0; cnt=0
    for t in range(lo,hi):
        while pi<len(pos) and pos[pi]<t-30: pi+=1
        if pi<len(pos) and pos[pi]<=t+30: cnt+=1
    print("  n in [%d,%d): UP events %d, DOWN events %d ; spacing between events: median %d, mean %.0f, max %d ; steps within 30 of a break: %.1f%%"%(lo,hi,len(up),len(dn),med,mean,gaps[-1] if gaps else 0,100*cnt/(hi-lo)))

print("\n=== B3. What an UP and a DOWN break do to the level (mean of high+low branch), in units of n")
def level(i): return (s[i]+s[i+1])/2
upj=[]; dnj=[]
for st,k,L in events:
    if st<200 or st+L+6>N: continue
    before=level(st-3); after=level(st+L+1)
    (upj if k==2 else dnj).append((after-before)/st)
if upj: print("  UP events: n=%d  mean level change %+.3f n  (min %+.2f, max %+.2f)"%(len(upj),sum(upj)/len(upj),min(upj),max(upj)))
if dnj: print("  DOWN events: n=%d  mean level change %+.3f n  (min %+.2f, max %+.2f)"%(len(dnj),sum(dnj)/len(dnj),min(dnj),max(dnj)))
print("  sum over all events of level change vs a(N): events %.0f, a(N)=%d"%(sum((level(st+L+1)-level(st-3)) for st,k,L in events if st>=4 and st+L+3<=N),s[N]))

print("\n=== B4. The kite by era: lag 1, residual = a(n) - centered 61-term mean, signs taken about zero")
pre=array('q',[0])*(N+2)
acc=0
for i in range(N+1):
    acc+=s[i]; pre[i+1]=acc
def resid(i):
    lo=max(0,i-30); hi=min(N,i+30)
    return s[i]-(pre[hi+1]-pre[lo])/(hi-lo+1)
def jacobi3(C):
    A=[row[:] for row in C]
    for _ in range(100):
        if abs(A[0][1])+abs(A[0][2])+abs(A[1][2])<1e-15: break
        for p,q in ((0,1),(0,2),(1,2)):
            if abs(A[p][q])<1e-18: continue
            th=0.5*math.atan2(2*A[p][q],A[q][q]-A[p][p]); c=math.cos(th); sn=math.sin(th)
            for k in range(3):
                akp=A[k][p]; akq=A[k][q]; A[k][p]=c*akp-sn*akq; A[k][q]=sn*akp+c*akq
            for k in range(3):
                apk=A[p][k]; aqk=A[q][k]; A[p][k]=c*apk-sn*aqk; A[q][k]=sn*apk+c*aqk
    return sorted([A[0][0],A[1][1],A[2][2]],reverse=True)
for lo,hi in [(0,598)]+[(e[0],e[1]-2) for e in eras[1:]]:
    octs=Counter(); col=Counter(); offb=0; off=0; zz=0; zzb=0
    dplane_b=0.0; nb=0; dplane_n=0.0; nn=0
    C=[[0.0]*3 for _ in range(3)]; M=[0.0]*3; cnt=0
    r0=resid(lo); r1=resid(lo+1)
    for t in range(lo,hi):
        r2=resid(t+2)
        k=('+' if r0>=0 else '-')+('+' if r1>=0 else '-')+('+' if r2>=0 else '-')
        octs[k]+=1
        if k=='+-+' or k=='-+-':
            col[(k,mv[t])]+=1
        hasb=brk[t+1] or brk[t+2]
        sc=max(t,1)
        d=abs(r0-r2)/sc
        if hasb: dplane_b+=d; nb+=1
        else: dplane_n+=d; nn+=1
        if k not in ('+-+','-+-','+++','---'):
            off+=1; offb+=1 if hasb else 0
        if t>=30:
            p=(r0/sc,r1/sc,r2/sc); cnt+=1
            for i in range(3):
                M[i]+=p[i]
                for j in range(3): C[i][j]+=p[i]*p[j]
        r0,r1=r1,r2
    tot=hi-lo
    print("\n  n in [%d,%d): %d points"%(lo,hi,tot))
    for k,c in octs.most_common(): print("    (%s) %7d  %5.1f%%"%(','.join(k),c,100*c/tot))
    zzt=octs['+-+']+octs['-+-']; sm=octs['+++']+octs['---']
    print("    zigzag octants %.1f%% ; same-sign octants %.1f%% ; other four %.1f%%"%(100*zzt/tot,100*sm/tot,100*off/tot))
    print("    in (+,-,+): adds %d subs %d ; in (-,+,-): adds %d subs %d"%(col[('+-+',2)],col[('+-+',1)],col[('-+-',2)],col[('-+-',1)]))
    print("    off-plane points with a double move inside their 3 steps: %d of %d"%(offb,off))
    print("    mean |x-z|/n: with a double move %.4f (n=%d) ; without %.5f (n=%d)"%(dplane_b/max(nb,1),nb,dplane_n/max(nn,1),nn))
    if cnt:
        m=[v/cnt for v in M]; Cv=[[C[i][j]/cnt-m[i]*m[j] for j in range(3)] for i in range(3)]
        l=jacobi3(Cv); tr=sum(l)
        print("    PCA of (r/n) cloud: variance shares %.3f %.3f %.3f"%(l[0]/tr,l[1]/tr,l[2]/tr))
