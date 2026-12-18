import math, random
from collections import Counter

N=200000

def primes(k):
    lim=3000000; sv=bytearray([1])*(lim+1); sv[0]=sv[1]=0
    for i in range(2,int(lim**0.5)+1):
        if sv[i]: sv[i*i::i]=bytearray(len(sv[i*i::i]))
    out=[i for i in range(lim+1) if sv[i]]
    return out[:k]
P=[0]+primes(N+5)

def memory_rule(step, start=0):
    # Recaman-type: subtract if positive and new, else add
    s=[start]; seen={start}
    for n in range(1,N+1):
        d=step(n); b=s[-1]-d
        v=b if (b>0 and b not in seen) else s[-1]+d
        s.append(v); seen.add(v)
    return s

def floor_rule(step, start=0, strict=False):
    # no memory: subtract whenever there is room above zero, else add
    s=[start]
    for n in range(1,N+1):
        d=step(n); a=s[-1]
        ok = a>d if strict else a>=d
        s.append(a-d if ok else a+d)
    return s

def variation1():
    # subtract n if positive and new; otherwise add n+i with the smallest i>=0 that gives a new number
    s=[0]; seen={0}
    for n in range(1,N+1):
        b=s[-1]-n
        if b>0 and b not in seen: v=b
        else:
            v=s[-1]+n
            while v in seen: v+=1
        s.append(v); seen.add(v)
    return s

def pure_alternation():
    s=[0]
    for n in range(1,N+1): s.append(s[-1]+(n if n%2 else -n))
    return s

def random_signs(seed):
    r=random.Random(seed); s=[0]
    for n in range(1,N+1): s.append(s[-1]+(n if r.random()<0.5 else -n))
    return s

def constant_step(seed):
    # steps of size 1000, alternating, with random double moves: no growth in step size
    r=random.Random(seed); s=[0]; last=-1; force=0
    for n in range(1,N+1):
        if force: sg=last; force-=1
        else:
            sg=-last
            if r.random()<0.6/math.sqrt(n+50): force=1
        s.append(s[-1]+sg*1000); last=sg
    return s

def flip_map(seed):
    # x -> -1.00005 x : a period-2 swing that grows geometrically, with occasional skipped flips
    r=random.Random(seed); x=1.0; s=[0.0]; lvl=0.0
    for n in range(1,N+1):
        if r.random()<0.6/math.sqrt(n+50): pass
        else: x=-x
        x*=1.00005
        s.append(s[-1]+x)
    return s

def analyze(name,s):
    d=[0]+[abs(s[n]-s[n-1]) for n in range(1,N+1)]
    e=[0]+[1 if s[n]>s[n-1] else -1 for n in range(1,N+1)]
    alt=sum(1 for n in range(2,N+1) if e[n]!=e[n-1])/(N-1)
    AA=sum(1 for n in range(2,N+1) if e[n]==1 and e[n-1]==1); SS=sum(1 for n in range(2,N+1) if e[n]==-1 and e[n-1]==-1)
    runs={1:Counter(),-1:Counter()}; cur=e[1]; L=1
    for n in range(2,N+1):
        if e[n]==cur: L+=1
        else: runs[cur][min(L,6)]+=1; cur=e[n]; L=1
    pre=[0]
    for v in s: pre.append(pre[-1]+v)
    def r(i):
        lo=max(0,i-30); hi=min(N,i+30)
        return s[i]-(pre[hi+1]-pre[lo])/(hi-lo+1)
    brk=[0]*(N+3)
    for n in range(2,N+1):
        if e[n]==e[n-1]: brk[n]=1
    cb=[0]
    for v in brk: cb.append(cb[-1]+v)
    lo0=N//10
    zz=0; tot=0; qs=[]
    r0=r(lo0); r1=r(lo0+1)
    for t in range(lo0,N-32):
        r2=r(t+2)
        tot+=1
        if (r0>0)!=(r1>0) and (r1>0)!=(r2>0): zz+=1
        if cb[min(N+2,t+34)]-cb[max(0,t-31)]==0:
            m=(d[t]+d[t+1])/2
            if m>0: qs.append(r0*e[t]/m)
        r0,r1=r1,r2
    qs.sort()
    if qs:
        q=lambda p: qs[int(p*(len(qs)-1))]
        qtxt="median %.4f, 1%%-99%% %.4f to %.4f (%d clean points)"%(q(.5),q(.01),q(.99),len(qs))
    else: qtxt="no clean points"
    early=sum(brk[N//100:N//10])/(N//10-N//100)*1000; late=sum(brk[N//10:N+1])/(N-N//10)*1000
    nS=sum(1 for n in range(1,N+1) if e[n]==-1)
    print("\n### %s"%name)
    print("  first terms: %s"%", ".join(str(int(v)) for v in s[:18]))
    print("  step size at n=1000, 10000, 100000: %.4g, %.4g, %.4g"%(d[1000],d[10000],d[100000]))
    print("  moves that differ from the one before: %.2f%% ; subtract share %.4f ; double adds %d, double subtracts %d"%(100*alt,nS/N,AA,SS))
    print("  add-run lengths %s ; subtract-run lengths %s  (6 means 6 or more)"%(dict(sorted(runs[1].items())),dict(sorted(runs[-1].items()))))
    print("  double moves per 1000 steps: n in [N/100,N/10) %.2f ; n in [N/10,N] %.2f"%(early,late))
    print("  points in the two zigzag octants (n >= N/10): %.1f%%"%(100*zz/tot))
    print("  clean-run reach divided by the local step size: %s"%qtxt)
    print("  a(N) = %.4g ; a(N) / (step size at N) = %.3f"%(s[N],s[N]/d[N] if d[N] else 0))

def parity_rule(add_if_even):
    # a(n) = a(n-1)+n if a(n-1) is even (or odd), otherwise a(n-1)-n
    s=[0]
    for n in range(1,N+1):
        even=(s[-1]%2==0)
        s.append(s[-1]+n if even==add_if_even else s[-1]-n)
    return s

def abs_rule():
    # a(n) = |a(n-1)-n| if new, otherwise a(n-1)+n
    s=[0]; seen={0}
    for n in range(1,N+1):
        b=abs(s[-1]-n)
        v=b if b not in seen else s[-1]+n
        s.append(v); seen.add(v)
    return s

CASES=[
 ("1. Recaman (reference): step n, subtract if positive and new, else add", lambda: memory_rule(lambda n:n)),
 ("2. No memory, step n: subtract if a(n-1) >= n, else add (start 0)", lambda: floor_rule(lambda n:n)),
 ("3. No memory, step n: subtract if a(n-1) > n, else add (start 1)", lambda: floor_rule(lambda n:n+1,start=1,strict=True)),
 ("4. Recaman rule with step n^2", lambda: memory_rule(lambda n:n*n)),
 ("5. No memory, step n^2: add if a(n-1) < n^2, else subtract", lambda: floor_rule(lambda n:n*n)),
 ("6. Recaman rule with step = n-th prime", lambda: memory_rule(lambda n:P[n])),
 ("7. Recaman variation: subtract n if positive and new, else add n+i (smallest i giving a new number)", variation1),
 ("8. Recaman rule started from 2", lambda: memory_rule(lambda n:n,start=2)),
 ("9. Pure alternation 0, 1, -1, 2, -2, ...", pure_alternation),
 ("10. Random signs, step n", lambda: random_signs(5)),
 ("11. Constant step 1000, alternating with random double moves", lambda: constant_step(5)),
 ("12. Flip map: swing grows by 0.005% per step, with random skipped flips", lambda: flip_map(5)),
 ("13. Parity rule: add n if a(n-1) is even, otherwise subtract n", lambda: parity_rule(True)),
 ("14. Parity rule: add n if a(n-1) is odd, otherwise subtract n", lambda: parity_rule(False)),
 ("15. a(n) = |a(n-1) - n| if new, otherwise a(n-1) + n", abs_rule),
 ("16. No memory, step = n-th prime: subtract if a(n-1) > prime(n), else add", lambda: floor_rule(lambda n:P[n],strict=True)),
]
import sys
want=set(int(x) for x in sys.argv[1:])
for i,(name,fn) in enumerate(CASES,1):
    if not want or i in want: analyze(name,fn())
