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

def climber(N,seed,every):
    # +-n steps, alternating, with a triple add forced about once every `every` steps and NO double subtracts.
    # Built to grow like n^2: the analogue of the growth conjecture being false.
    rnd=random.Random(seed)
    s=array('q',[0])*(N+2); mv=bytearray(N+2); prev=0; last=1; force=[]
    for n in range(1,N+2):
        if force: want=force.pop()
        else:
            want=1 if last==2 else 2
            if want==2 and n>50 and rnd.random()<2.0/every: force=[2,2]
        if want==1 and prev-n<=0: want=2
        v=prev-n if want==1 else prev+n
        s[n]=v; mv[n]=want; prev=v; last=want
    return s,mv

def resid_fn(s):
    pre=array('q',[0])*(N+3); acc=0
    for i in range(N+2):
        acc+=s[i]; pre[i+1]=acc
    def r(i):
        lo=max(0,i-30); hi=min(N+1,i+30)
        return s[i]-(pre[hi+1]-pre[lo])/(hi-lo+1)
    return r

def halves(name,s,mv,eras):
    r=resid_fn(s)
    print("\n##### %s"%name)
    nS=sum(1 for n in range(1,N+1) if mv[n]==1)
    print("  subtract share %.5f ; a(N)/N = %.2f ; a(N)/N^2 = %.6f"%(nS/N,s[N]/N,s[N]/N/N))
    print("  reach of each side, residual divided by step number (the clean-run value is 30/61 = 0.4918):")
    for lo,hi in eras:
        A=[]; S=[]
        for t in range(lo,hi):
            v=r(t)/t
            (A if mv[t]==2 else S).append(v)
        A.sort(); S.sort()
        q=lambda L,p: L[int(p*(len(L)-1))]
        print("    n in [%d,%d): adds %d, subs %d | mean: add %+.4f sub %+.4f | median: add %+.4f sub %+.4f | farthest 1%%: add %+.3f sub %+.3f | extreme: add %+.3f sub %+.3f"%(
            lo,hi,len(A),len(S),sum(A)/len(A),sum(S)/len(S),q(A,.5),q(S,.5),q(A,.99),q(S,.01),A[-1],S[0]))
    return r

s,mv=recaman(N)
eras=[(61,570),(600,10000),(10000,100000),(100000,1000000)]
r=halves("REAL sequence",s,mv,eras)

print("\n  triple-subtract template (isolated), point/step:")
cb=array('l',[0])*(N+4); c=0
for n in range(N+3):
    c+=1 if (2<=n<=N and mv[n]==mv[n-1]) else 0; cb[n+1]=c
cnt=lambda lo,hi: cb[min(N+3,hi+1)]-cb[max(0,lo)]
tr=[b for b in range(1000,N-100) if mv[b]==1 and mv[b+1]==1 and mv[b+2]==1 and mv[b-1]==2 and mv[b+3]==2 and cnt(b-45,b)==0 and cnt(b+3,b+48)==0]
for o in (-2,-1,0,1):
    vals=[[r(b+o)/b,r(b+o+1)/b,r(b+o+2)/b] for b in tr]
    if vals:
        m=[sum(v[k] for v in vals)/len(vals) for k in range(3)]
        print("     point %+d: (%+.3f, %+.3f, %+.3f)   (%d events)"%(o,m[0],m[1],m[2],len(tr)))

print("\n  the tool's own numbers (600 terms):")
T=600
pre=[0]
for i in range(T): pre.append(pre[-1]+s[i])
rr=[s[i]-(pre[min(T-1,i+30)+1]-pre[max(0,i-30)])/(min(T-1,i+30)-max(0,i-30)+1) for i in range(T)]
mn=min(rr); mx=max(rr)
zero=(0-mn)/(mx-mn)*2-1
print("    smallest residual %.1f (step %d), largest %.1f (step %d) ; the true centre (residual zero) is drawn at %.3f on each axis, not at 0"%(mn,rr.index(mn),mx,rr.index(mx),zero))
norm=[(v-mn)/(mx-mn)*2-1 for v in rr]
rx,ry=0.3,-0.5
zs=[]
for t in range(T-2):
    x,y,z=norm[t],norm[t+1],norm[t+2]
    z1=-x*math.sin(ry)+z*math.cos(ry); z2=y*math.sin(rx)+z1*math.cos(rx)
    zs.append(z2)
print("    free view at its starting angle: depth runs from %.2f to %.2f, so the nearest point is drawn %.1f times larger than the farthest"%(min(zs),max(zs),(max(zs)+2.5)/(min(zs)+2.5)))
print("    largest possible ratio at any angle (points reach %.2f from the tool's origin): %.1f"%(max(math.sqrt(norm[t]**2+norm[t+1]**2+norm[t+2]**2) for t in range(T-2)),(2.5+max(math.sqrt(norm[t]**2+norm[t+1]**2+norm[t+2]**2) for t in range(T-2)))/(2.5-max(math.sqrt(norm[t]**2+norm[t+1]**2+norm[t+2]**2) for t in range(T-2)))))
edge=[t for t in range(T) if t<30 or t>T-31]
print("    terms whose average is cut short by the ends of the data: %d of 600 (the first 30 and last 30)"%len(edge))

for every in (300,):
    s2,mv2=climber(N,7,every)
    halves("CLIMBER: same +-n steps, a triple add about every %d steps, no double subtracts (grows like n^2)"%every,s2,mv2,eras)
