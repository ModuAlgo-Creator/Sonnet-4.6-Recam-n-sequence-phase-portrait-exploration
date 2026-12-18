import math, sys

def recaman(N):
    s=[0]*N; seen={0}; mv=['A']*N; rev=[False]*N; cause=[None]*N
    for n in range(1,N):
        b=s[n-1]-n
        if b>0 and b not in seen:
            s[n]=b; mv[n]='S'
        else:
            f=s[n-1]+n
            cause[n]='floor' if b<=0 else 'hit'
            rev[n]=f in seen
            s[n]=f
        seen.add(s[n])
    return s,mv,rev,cause

def moving_avg(a,w):
    N=len(a); pre=[0]
    for v in a: pre.append(pre[-1]+v)
    out=[]
    for i in range(N):
        lo=max(0,i-w); hi=min(N-1,i+w)
        out.append((pre[hi+1]-pre[lo])/(hi-lo+1))
    return out

def normalize(a):
    mn=min(a); mx=max(a); r=(mx-mn) or 1
    return [(v-mn)/r*2-1 for v in a]

def jacobi3(C):
    A=[row[:] for row in C]; V=[[1,0,0],[0,1,0],[0,0,1]]
    for _ in range(100):
        off=abs(A[0][1])+abs(A[0][2])+abs(A[1][2])
        if off<1e-15: break
        for p,q in ((0,1),(0,2),(1,2)):
            if abs(A[p][q])<1e-18: continue
            th=0.5*math.atan2(2*A[p][q],A[q][q]-A[p][p])
            c=math.cos(th); s=math.sin(th)
            for k in range(3):
                akp=A[k][p]; akq=A[k][q]
                A[k][p]=c*akp-s*akq; A[k][q]=s*akp+c*akq
            for k in range(3):
                apk=A[p][k]; aqk=A[q][k]
                A[p][k]=c*apk-s*aqk; A[q][k]=s*apk+c*aqk
            for k in range(3):
                vkp=V[k][p]; vkq=V[k][q]
                V[k][p]=c*vkp-s*vkq; V[k][q]=s*vkp+c*vkq
    ev=[(A[i][i],[V[0][i],V[1][i],V[2][i]]) for i in range(3)]
    ev.sort(key=lambda t:-t[0])
    return ev

def cov(pts):
    n=len(pts); m=[sum(p[k] for p in pts)/n for k in range(3)]
    C=[[0]*3 for _ in range(3)]
    for p in pts:
        d=[p[k]-m[k] for k in range(3)]
        for i in range(3):
            for j in range(3): C[i][j]+=d[i]*d[j]
    return [[C[i][j]/n for j in range(3)] for i in range(3)]

N=600
s,mv,rev,cause=recaman(N)
trend=moving_avg(s,30)
res=normalize([s[i]-trend[i] for i in range(N)])

print("=== A1. Tool settings: N=600, centered +/-30 window (61 terms), normalized to [-1,1]")
nS=sum(1 for n in range(1,N) if mv[n]=='S'); nA=N-1-nS
print("moves in 599 steps: S=%d A=%d ; revisits=%d"%(nS,nA,sum(rev)))

print("\n=== A2. Octants at lag 1 (point t colored by move t, as the tool does)")
octs={}
pts=[]
for t in range(N-2):
    p=(res[t],res[t+1],res[t+2]); pts.append(p)
    k=''.join('+' if v>=0 else '-' for v in p)
    d=octs.setdefault(k,{'S':0,'A':0})
    d[mv[t]]+=1
tot=len(pts)
for k,d in sorted(octs.items(), key=lambda kv:-(kv[1]['S']+kv[1]['A'])):
    c=d['S']+d['A']; print("  (%s) %4d  %5.1f%%   S=%d A=%d"%(','.join(k),c,100*c/tot,d['S'],d['A']))
four=sum(octs.get(k,{'S':0,'A':0})['S']+octs.get(k,{'S':0,'A':0})['A'] for k in ('+-+','-+-','+++','---'))
two=sum(octs.get(k,{'S':0,'A':0})['S']+octs.get(k,{'S':0,'A':0})['A'] for k in ('+-+','-+-'))
print("  four x=z-type octants: %d/%d = %.1f%% ; the two zigzag octants alone: %.1f%%"%(four,tot,100*four/tot,100*two/tot))

print("\n=== A3. PCA by lag (variance shares, tool's balance score gm/am, leading axis)")
best=None; rows=[]
for lag in range(1,31):
    P=[(res[i],res[i+lag],res[i+2*lag]) for i in range(N-2*lag)]
    ev=jacobi3(cov(P)); l=[max(e[0],1e-12) for e in ev]; tr=sum(l)
    score=(l[0]*l[1]*l[2])**(1/3)/(tr/3)
    v1=ev[0][1]
    sg=1 if v1[0]>=0 else -1
    rows.append((lag,l[0]/tr,l[1]/tr,l[2]/tr,score,[sg*x for x in v1]))
for r in rows:
    print("  lag %2d  shares %.3f %.3f %.3f  balance %.3f  v1=(%+.2f,%+.2f,%+.2f)"%(r[0],r[1],r[2],r[3],r[4],r[5][0],r[5][1],r[5][2]))
top=sorted(rows[:28],key=lambda r:-r[4])[:6]
print("  top balance lags (1..28):", [(r[0],round(r[4],3)) for r in top])

print("\n=== A4. Line wiring: the tools sort points by depth, then join neighbours in that order")
def wiring(lag, depthfn, npts=None):
    P=[(res[i],res[i+lag],res[i+2*lag]) for i in range(N-2*lag)]
    if npts: P=P[:npts]
    order=sorted(range(len(P)), key=lambda i:depthfn(P[i]))
    adj=sum(1 for a,b in zip(order,order[1:]) if abs(a-b)==1)
    return adj, len(P)-1
for lag in (1,2,7):
    P=[(res[i],res[i+lag],res[i+2*lag]) for i in range(N-2*lag)]
    ev=jacobi3(cov(P)); v1,v2,v3=ev[0][1],ev[1][1],ev[2][1]
    dot=lambda a,b:a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
    rx,ry=0.3,-0.5
    def free(p):
        x,y,z=p; cy=math.cos(ry); sy=math.sin(ry); cx=math.cos(rx); sx=math.sin(rx)
        z1=-x*sy+z*cy; return y*sx+z1*cx
    for name,fn in (('face',lambda p:dot(p,v3)),('top',lambda p:dot(p,v2)),('side',lambda p:dot(p,v1)),('free',free)):
        a,n=wiring(lag,fn)
        print("  lag %d %-4s view: %3d of %d drawn segments join time-consecutive points (%.1f%%)"%(lag,name,a,n,100*a/n))

print("\n=== A5. Periodogram of the residual (top periods)")
def dft_power(x):
    n=len(x); m=sum(x)/n; x=[v-m for v in x]; out=[]
    for k in range(1,n//2+1):
        re=sum(x[t]*math.cos(2*math.pi*k*t/n) for t in range(n))
        im=sum(x[t]*math.sin(2*math.pi*k*t/n) for t in range(n))
        out.append((re*re+im*im,k))
    return out
pw=dft_power(res); totp=sum(p for p,k in pw)
pw.sort(reverse=True)
for p,k in pw[:8]:
    print("  period %.2f steps  power share %.1f%%"%(N/k,100*p/totp))

print("\n=== A6. Autocorrelation of residual at chosen lags")
m=sum(res)/N; var=sum((v-m)**2 for v in res)
def ac(L): return sum((res[t]-m)*(res[t+L]-m) for t in range(N-L))/var
for L in (1,2,3,7,14,28,29,30,58,60):
    print("  lag %2d  autocorr %+.3f"%(L,ac(L)))

print("\n=== A7. Orange vs cyan size at tool settings")
S=[res[t] for t in range(1,N) if mv[t]=='S']; A=[res[t] for t in range(1,N) if mv[t]=='A']
print("  mean residual: S %+.3f  A %+.3f ; mean |res|: S %.3f A %.3f"%(sum(S)/len(S),sum(A)/len(A),sum(map(abs,S))/len(S),sum(map(abs,A))/len(A)))
rS=[(s[t]-trend[t])/t for t in range(61,N-30) if mv[t]=='S']; rA=[(s[t]-trend[t])/t for t in range(61,N-30) if mv[t]=='A']
print("  scaled by n (t=61..569): mean r/n  S %+.3f  A %+.3f"%(sum(rS)/len(rS),sum(rA)/len(rA)))

print("\n=== A8. Breaks (two adds in a row = UP, two subtracts in a row = DOWN) in 600 terms")
ups=[n for n in range(2,N) if mv[n]=='A' and mv[n-1]=='A']
dns=[n for n in range(2,N) if mv[n]=='S' and mv[n-1]=='S']
print("  UP breaks: %d   DOWN breaks: %d"%(len(ups),len(dns)))
print("  UP at:", ups)
print("  DOWN at:", dns)
brk=set(ups)|set(dns)
# cross-tab: lag-1 points off the 4 octants vs a break inside the 3-step window
inwin=lambda t: any(n in brk for n in (t+1,t+2))
near=lambda t,w: any(n in brk for n in range(t-w,t+w+3))
offp=[t for t in range(N-2) if ''.join('+' if v>=0 else '-' for v in pts[t]) not in ('+-+','-+-','+++','---')]
print("  off-plane-octant points: %d ; with a break inside their 3-step window: %d"%(len(offp),sum(1 for t in offp if inwin(t))))
zz=[t for t in range(N-2) if ''.join('+' if v>=0 else '-' for v in pts[t]) in ('+-+','-+-')]
print("  zigzag-octant points: %d ; with a break inside their window: %d"%(len(zz),sum(1 for t in zz if inwin(t))))
same=[t for t in range(N-2) if ''.join('+' if v>=0 else '-' for v in pts[t]) in ('+++','---')]
print("  (+,+,+)/(-,-,-) points: %d ; break inside window: %d ; break within 30 steps: %d"%(len(same),sum(1 for t in same if inwin(t)),sum(1 for t in same if near(t,30))))
# distance from x=z plane
dist=lambda p: abs(p[0]-p[2])/math.sqrt(2)
bw=[dist(pts[t]) for t in range(N-2) if inwin(t)]; nb=[dist(pts[t]) for t in range(N-2) if not inwin(t)]
print("  mean distance from the x=z plane: windows with a break %.4f (n=%d) ; without %.4f (n=%d)"%(sum(bw)/len(bw),len(bw),sum(nb)/len(nb),len(nb)))

print("\n=== A9. The steps Modu flagged (trail k = step k-1). cols: step value move [revisit] [break] [why add]")
for n in list(range(64,76))+list(range(84,108)):
    tag=''
    if n in ups: tag='UP-BREAK'
    if n in dns: tag='DOWN-BREAK'
    print("  step %3d (trail %3d)  a=%4d  %s %s %s %s"%(n,n+1,s[n],mv[n],'revisit' if rev[n] else '       ',tag,('('+cause[n]+')') if cause[n] else ''))
