import sys, math, cmath
from array import array
from collections import Counter

NMAX=int(float(sys.argv[1])) if len(sys.argv)>1 else 1000000

def generate(N, start=0):
    s=array('q',[0])*(N+2); mv=bytearray(N+2); rv=bytearray(N+2)
    cap=1<<16; first=bytearray(cap)
    s[0]=start; first[start]=3; prev=start
    for n in range(1,N+2):
        b=prev-n
        if b>0 and not first[b]:
            v=b; mv[n]=1; first[v]=1
        else:
            v=prev+n; mv[n]=2
            if v>=cap:
                while v>=cap: cap*=2
                first.extend(bytes(cap-len(first)))
            if first[v]: rv[n]=1
            else: first[v]=2
        s[n]=v; prev=v
    return s,mv,rv,first

s,mv,rv,first=generate(NMAX)
N=NMAX
pre=array('q',[0])*(N+3); acc=0
for i in range(N+2):
    acc+=s[i]; pre[i+1]=acc
def resid(i):
    lo=max(0,i-30); hi=min(N+1,i+30)
    return s[i]-(pre[hi+1]-pre[lo])/(hi-lo+1)

# break flags: brk[n]=1 if move n equals move n-1
brk=bytearray(N+3)
for n in range(2,N+2):
    if mv[n]==mv[n-1]: brk[n]=1
# distance to nearest break: clean[t]=1 if no break position within [t-31, t+33]
cb=array('l',[0])*(N+4); c=0
for n in range(N+3):
    c+=brk[n]; cb[n+1]=c
def clean(t):
    lo=max(0,t-31); hi=min(N+2,t+34)
    return cb[hi]-cb[lo]==0

print("=== D1. Exact formula inside a clean run: r_t = +(30/61)(t+1/2) after an add, -(30/61)(t+1/2) after a subtract")
K=30/61; ncl=0; maxerr=0.0; bad=0; octbad=0
lim=min(N-40,1000000)
for t in range(62,lim):
    if clean(t):
        ncl+=1
        r=resid(t); want=K*(t+0.5)*(1 if mv[t]==2 else -1)
        e=abs(r-want)
        if e>maxerr: maxerr=e
        if e>1e-6: bad+=1
print("  clean points checked (t=62..%d, no double move within 31 steps): %d ; exceptions: %d ; largest error: %.2e"%(lim,ncl,bad,maxerr))

print("\n=== D2. Rings: off-plane coordinate z-x for the point at t is a(t+2)-a(t) minus the average's 2-step change")
viol=0; nAA=0; nSS=0
for t in range(0,min(N-2,1000000)):
    d=s[t+2]-s[t]
    if mv[t+1]==2 and mv[t+2]==2:
        nAA+=1; viol+= (d!=2*t+3)
    elif mv[t+1]==1 and mv[t+2]==1:
        nSS+=1; viol+= (d!=-(2*t+3))
    else:
        viol+= (abs(d)!=1)
print("  a(t+2)-a(t) = +(2t+3) on a double add (%d cases), -(2t+3) on a double subtract (%d cases), +-1 otherwise ; violations: %d"%(nAA,nSS,viol))
# tool units for first 600 terms
T=600
rr=[s[i]-(pre[min(T-1,i+30)+1]-pre[max(0,i-30)])/(min(T-1,i+30)-max(0,i-30)+1) for i in range(T)]
rng=max(rr)-min(rr)
print("  first 600 terms: residual range %.1f, so 1 raw unit = %.5f tool units"%(rng,2/rng))
print("  rings in the tool (step t, kind, off-plane size (z-x)/sqrt2 in tool units):")
out=[]
for t in range(0,T-2):
    if mv[t+1]==mv[t+2]:
        out.append("%d%s%.2f"%(t,'U' if mv[t+1]==2 else 'D',(rr[t+2]-rr[t])/math.sqrt(2)*2/rng))
print("   "+"  ".join(out))

print("\n=== D7. Ring sum identity: a(N)+a(N-1) = a(1)+a(0) + sum_UP(2t+3) - sum_DOWN(2t+3) + (#SA - #AS)")
for M in [m for m in (600,10000,100000,1000000,10000000) if m<=N]:
    up=dn=0; sa=0
    for t in range(0,M-1):
        a1=mv[t+1]; a2=mv[t+2]
        if a1==2 and a2==2: up+=2*t+3
        elif a1==1 and a2==1: dn+=2*t+3
        elif a1==1: sa+=1
        else: sa-=1
    lhs=s[M]+s[M-1]; rhs=s[1]+s[0]+up-dn+sa
    print("  N=%d: sum of UP ring sizes %d, DOWN ring sizes %d, difference %d ; a(N)+a(N-1)=%d ; identity holds: %s ; UP sum / N^2 = %.5f"%(M,up,dn,up-dn,lhs,lhs==rhs,up/M/M))

print("\n=== D6. Revisits and coverage")
print("  share of adds that land on a visited number, by octave of n:")
k=64; rows=[]
while 2*k<=N:
    a=r=0; mn=10**18
    for n in range(k,2*k):
        if mv[n]==2:
            a+=1; r+=rv[n]
        if s[n]<mn: mn=s[n]
    rows.append((k,2*k,100*r/a,mn))
    k*=2
print("   "+"  ".join("[%d,%d):%.1f%%"%(a,b,p) for a,b,p,m in rows))
print("  lowest value the sequence touches in each octave:")
print("   "+"  ".join("[%d,%d):%d"%(a,b,m) for a,b,p,m in rows))
best=cur=0; bestn=0
for n in range(1,N+1):
    if mv[n]==2:
        if rv[n]:
            cur+=1
            if cur>best: best=cur; bestn=n
        else: cur=0
print("  longest unbroken streak of adds that all land on visited numbers: %d adds, ending at step %d"%(best,bestn))
for M in [m for m in (1000000,10000000) if m<=N]:
    # recompute visited-at-M
    vis=bytearray(max(s[i] for i in range(M+1))+1)
    for i in range(M+1): vis[s[i]]=1
    distinct=sum(vis); R=sum(rv[1:M+1]); nS=sum(1 for n in range(1,M+1) if mv[n]==1)
    print("  N=%d: distinct values %d = N+1-revisits (%d) : %s ; new numbers from subtracts %d (%.1f%%), from adds %d"%(M,distinct,M+1-R,distinct==M+1-R,nS,100*nS/(distinct-1),distinct-1-nS))
    for X in (M//10,M//2,M,2*M,4*M):
        X=min(X,len(vis)-1)
        print("    integers 1..%d visited: %.2f%%"%(X,100*sum(vis[1:X+1])/X))
    del vis

print("\n=== D4. Timing of the breaks (events = runs of 2+ equal moves)")
ev=[]; n=2
while n<=N:
    if brk[n]:
        st=n-1; kk=mv[n]; e=n
        while e+1<=N and mv[e+1]==kk: e+=1
        ev.append((st,'U' if kk==2 else 'D')); n=e+1
    else: n+=1
word=''.join(k for _,k in ev)
print("  events: %d (U=%d, D=%d)"%(len(ev),word.count('U'),word.count('D')))
big=Counter(word[i:i+2] for i in range(len(word)-1))
print("  what follows what: after U -> U %d, D %d ; after D -> U %d, D %d"%(big['UU'],big['UD'],big['DU'],big['DD']))
tri=Counter(word[i:i+3] for i in range(len(word)-2))
print("  three in a row:", dict(tri.most_common()))
late=[(b[0]-a[0])/math.sqrt(a[0]) for a,b in zip(ev,ev[1:]) if a[0]>=N//100]
late.sort()
q=lambda p: late[int(p*(len(late)-1))]
print("  gap between events divided by sqrt(n), n >= N/100 (%d gaps): 10%% %.3f, median %.3f, 90%% %.3f, 99%% %.2f, max %.2f, mean %.3f"%(len(late),q(.1),q(.5),q(.9),q(.99),late[-1],sum(late)/len(late)))
gaps=[b[0]-a[0] for a,b in zip(ev,ev[1:]) if a[0]>=N//100]
m=sum(gaps)/len(gaps);
ac1=sum((gaps[i]-m)*(gaps[i+1]-m) for i in range(len(gaps)-1))/sum((g-m)**2 for g in gaps)
print("  correlation between one gap and the next: %+.3f"%ac1)

print("\n=== D3. Spectrum (Hann window, length 2^18, n from 262144)")
L=1<<18; n0=1<<18
if N>=n0+L+40:
    def fft(x):
        n=len(x); j=0
        x=list(x)
        for i in range(1,n):
            bit=n>>1
            while j&bit: j^=bit; bit>>=1
            j|=bit
            if i<j: x[i],x[j]=x[j],x[i]
        ln=2
        while ln<=n:
            w=cmath.exp(-2j*math.pi/ln); half=ln>>1
            ws=[1]*half
            for i in range(1,half): ws[i]=ws[i-1]*w
            for i in range(0,n,ln):
                for k2 in range(half):
                    u=x[i+k2]; v=x[i+k2+half]*ws[k2]
                    x[i+k2]=u+v; x[i+k2+half]=u-v
            ln<<=1
        return x
    hann=[0.5-0.5*math.cos(2*math.pi*i/L) for i in range(L)]
    def spec(sig,name,lowcut=None):
        m=sum(sig)/L
        X=fft([(sig[i]-m)*hann[i] for i in range(L)])
        P=[abs(X[k])**2 for k in range(1,L//2+1)]   # P[k-1] at frequency k/L
        tot=sum(P)
        p2=sum(P[k-1] for k in range(int(0.49*L),L//2+1))
        print("  -- %s: share of power at period 2.00-2.04: %.1f%%"%(name,100*p2/tot))
        rest=[(P[k-1],k) for k in range(1,int(0.49*L))]
        rtot=sum(p for p,k in rest)
        rest.sort(reverse=True)
        print("     strongest other lines: "+", ".join("period %.0f (%.1f%% of the rest)"%(L/k,100*p/rtot) for p,k in rest[:5]))
        print("     mean power by period band (share of the non-period-2 power, and per-bin level):")
        k=1; prevlvl=None; line=[]
        while k<int(0.49*L):
            hi=min(2*k,int(0.49*L)); band=P[k-1:hi-1]
            lvl=sum(band)/len(band)
            slope='' if prevlvl is None else " slope %.2f"%(math.log(lvl/prevlvl)/math.log(2))
            line.append("       periods %7.1f-%-8.1f share %5.1f%%  level %.3e%s"%(L/hi,L/k,100*sum(band)/rtot,lvl,slope))
            prevlvl=lvl; k=hi
        print("\n".join(line))
    x=[resid(n0+i)/(n0+i) for i in range(L)]
    spec(x,"residual / n (what the tools plot, scaled)")
    lev=[(s[n0+i]+s[n0+i+1])/(2*(n0+i)) for i in range(L)]
    spec(lev,"level / n (the midpoint of the two branches, no averaging filter)")
else:
    print("  skipped (need N >= %d)"%(n0+L+40))

print("\n=== D5. Sensitivity to the starting value (same rule, start at 1 instead of 0)")
M=min(N,1000000)
s2,mv2,rv2,f2=generate(M,1)
def events(mvx):
    out=[]; n=2
    while n<=M:
        if mvx[n]==mvx[n-1]:
            st=n-1; kk=mvx[n]; e=n
            while e+1<=M and mvx[e+1]==kk: e+=1
            out.append(st); n=e+1
        else: n+=1
    return out
e1=events(mv); e2=events(mv2)
for lo,hi in ((1,1000),(1000,10000),(10000,100000),(100000,1000000)):
    if hi>M: break
    a=[x for x in e1 if lo<=x<hi]; b=set()
    for x in e2:
        if lo-3<=x<hi+3: b.update((x-2,x-1,x,x+1,x+2))
    same=sum(1 for n in range(lo,hi) if mv[n]==mv2[n])
    print("  n in [%d,%d): start-0 breaks %d, start-1 breaks %d ; start-0 breaks with a start-1 break within 2 steps: %d ; steps where both make the same move: %.1f%%"%(lo,hi,len(a),sum(1 for x in e2 if lo<=x<hi),sum(1 for x in a if x in b),100*same/(hi-lo)))
print("  a(n)/n at n=%d: start 0 -> %.3f, start 1 -> %.3f"%(M,s[M]/M,s2[M]/M))
