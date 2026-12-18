import math
from collections import Counter

def recaman(N):
    s=[0]*(N+1); seen={0}; mv=['A']*(N+1)
    for n in range(1,N+1):
        b=s[n-1]-n
        if b>0 and b not in seen: s[n]=b; mv[n]='S'
        else: s[n]=s[n-1]+n
        seen.add(s[n])
    return s,mv

def mavg(a,w):
    N=len(a); pre=[0]
    for v in a: pre.append(pre[-1]+v)
    return [(pre[min(N-1,i+w)+1]-pre[max(0,i-w)])/(min(N-1,i+w)-max(0,i-w)+1) for i in range(N)]

s,mv=recaman(599)   # a(0)..a(599) = the tool's 600 terms
N=600
res=[s[i]-t for i,t in enumerate(mavg(s,30))]
m=sum(res)/N; var=sum((v-m)**2 for v in res)
print("=== C1. Autocorrelation of the tool's residual, lags 1..30")
ac=[None]+[sum((res[t]-m)*(res[t+L]-m) for t in range(N-L))/var for L in range(1,61)]
print("  "+"  ".join("%d:%+.2f"%(L,ac[L]) for L in range(1,16)))
print("  "+"  ".join("%d:%+.2f"%(L,ac[L]) for L in range(16,31)))
print("  lags where |r(L)|, |r(2L)| are both under 0.10:", [L for L in range(1,29) if abs(ac[L])<0.10 and abs(ac[2*L])<0.10])
print("  score proxy max(|r(L)|,|r(2L)|) by lag:", ["%d:%.2f"%(L,max(abs(ac[L]),abs(ac[2*L]))) for L in (5,7,9,14,16,18)])

print("\n=== C2. Octants at lag 1, N=600, with a narrower 31-term window (half-width 15) and a 30-term trailing window")
for name,r in (("centered 31-term",[s[i]-t for i,t in enumerate(mavg(s,15))]),
               ("trailing 30-term",[s[i]-sum(s[max(0,i-29):i+1])/len(s[max(0,i-29):i+1]) for i in range(N)])):
    c=Counter(''.join('+' if v>=0 else '-' for v in (r[t],r[t+1],r[t+2])) for t in range(N-2))
    print("  %s:"%name, dict(c.most_common()))

print("\n=== C3. A clean example of each break, straight from the sequence")
for lo,hi,label in ((96,106,"UP break at steps 101-102 (three adds in a row)"),(104,114,"DOWN break at steps 110-111"),(228,240,"DOWN break at step 235")):
    print("  "+label)
    print("    "+"  ".join("%d:%s%d"%(n,mv[n],s[n]) for n in range(lo,hi+1)))

print("\n=== C4. UP-break spacing between n=224 and 511")
ups=[n for n in range(2,N) if mv[n]=='A' and mv[n-1]=='A' and mv[n-2]!='A']
dns=[n for n in range(2,N) if mv[n]=='S' and mv[n-1]=='S' and mv[n-2]!='S']
u=[x for x in ups if 220<=x<=520]; print("  UP starts:",u," gaps:",[b-a for a,b in zip(u,u[1:])])
d=[x for x in dns if 220<=x<=540]; print("  DOWN starts:",d)

print("\n=== C5. First revisit and the trail number that shows it in the step tool")
seen=set([0]);
for n in range(1,60):
    if mv[n]=='A' and s[n] in seen: print("  first revisit at step %d (value %d) -> trail number %d in the step tool"%(n,s[n],n+1)); break
    seen.add(s[n])
