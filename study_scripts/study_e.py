import math, cmath
from array import array

def generate(N, start=0):
    s=array('q',[0])*(N+2); mv=bytearray(N+2)
    cap=1<<16; first=bytearray(cap)
    s[0]=start; first[start]=1; prev=start
    for n in range(1,N+2):
        b=prev-n
        if b>0 and not first[b]:
            v=b; mv[n]=1
        else:
            v=prev+n; mv[n]=2
            if v>=cap:
                while v>=cap: cap*=2
                first.extend(bytes(cap-len(first)))
        first[v]=1; s[n]=v; prev=v
    return s,mv

N=1000000
s,mv=generate(N)
pre=array('q',[0])*(N+3); acc=0
for i in range(N+2):
    acc+=s[i]; pre[i+1]=acc

def fft(x):
    n=len(x); j=0; x=list(x)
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
            for k in range(half):
                u=x[i+k]; v=x[i+k+half]*ws[k]
                x[i+k]=u+v; x[i+k+half]=u-v
        ln<<=1
    return x

print("=== E1. Does the ~58-step period follow the averaging window?")
print("  first 600 terms (plain DFT), strongest periods longer than 2.2 steps:")
T=600
for w in (10,20,30,45,60):
    r=[s[i]-(pre[min(T-1,i+w)+1]-pre[max(0,i-w)])/(min(T-1,i+w)-max(0,i-w)+1) for i in range(T)]
    m=sum(r)/T; r=[v-m for v in r]
    pw=[]
    for k in range(1,int(T/2.2)):
        re=sum(r[t]*math.cos(2*math.pi*k*t/T) for t in range(T)); im=sum(r[t]*math.sin(2*math.pi*k*t/T) for t in range(T))
        pw.append((re*re+im*im,k))
    tot=sum(p for p,k in pw); pw.sort(reverse=True)
    print("    window %3d terms: "%(2*w+1)+", ".join("%.1f (%.0f%%)"%(T/k,100*p/tot) for p,k in pw[:4]))
print("  n from 262144, length 65536, residual/n (Hann), strongest periods longer than 2.2 steps and the busiest band:")
L=1<<16; n0=1<<18
hann=[0.5-0.5*math.cos(2*math.pi*i/L) for i in range(L)]
for w in (15,30,60,120):
    x=[(s[n0+i]-(pre[n0+i+w+1]-pre[n0+i-w])/(2*w+1))/(n0+i) for i in range(L)]
    m=sum(x)/L
    X=fft([(x[i]-m)*hann[i] for i in range(L)])
    P=[(abs(X[k])**2,k) for k in range(1,int(L/2.2))]
    tot=sum(p for p,k in P)
    # smoothed peak: best band of +-10% in period
    bands=[]
    per=8.0
    while per<4000:
        lo=L/(per*1.1); hi=L/(per/1.1)
        bands.append((sum(p for p,k in P if lo<=k<=hi)/tot,per)); per*=1.1
    bands.sort(reverse=True)
    P.sort(reverse=True)
    print("    window %3d terms: strongest lines "%(2*w+1)+", ".join("%.0f"%(L/k) for p,k in P[:4])+" ; busiest +-10%% band centred on period %.0f (%.0f%% of non-period-2 power)"%(bands[0][1],100*bands[0][0]))

print("\n=== E2. Sensitivity to the starting value")
def events(mvx,M):
    out=[]; n=2
    while n<=M:
        if mvx[n]==mvx[n-1]:
            st=n-1; kk=mvx[n]; e=n
            while e+1<=M and mvx[e+1]==kk: e+=1
            out.append(st); n=e+1
        else: n+=1
    return out
e0=events(mv,N)
for start in (1,2,3):
    s2,mv2=generate(N,start)
    e2=events(mv2,N)
    firstdiff=next((n for n in range(1,N+1) if mv[n]!=mv2[n]),None)
    shift=all(s2[n]-s[n]==start for n in range(0,2000))
    print("  start %d: first step where the move differs from start 0: %s ; is it just the start-0 sequence plus %d (first 2000 terms): %s"%(start,firstdiff,start,shift))
    near=set()
    for x in e2: near.update((x-2,x-1,x,x+1,x+2))
    for lo,hi in ((1,1000),(1000,10000),(10000,100000),(100000,1000000)):
        a=[x for x in e0 if lo<=x<hi]
        same=sum(1 for n in range(lo,hi) if mv[n]==mv2[n])
        print("     n in [%d,%d): start-0 breaks %d, start-%d breaks %d, shared within 2 steps %d ; same move on %.1f%% of steps"%(lo,hi,len(a),start,sum(1 for x in e2 if lo<=x<hi),sum(1 for x in a if x in near),100*same/(hi-lo)))
    print("     a(n)/n at n=1000000: start 0 %.3f, start %d %.3f"%(s[N]/N,start,s2[N]/N))
