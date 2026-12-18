import sys
from array import array

NMAX=1<<int(sys.argv[1]) if len(sys.argv)>1 else 1<<24
LATE=1<<20
KU=100000

cap=1<<20
vis=bytearray(cap); vis[0]=1
prev=0; m1=0
# a "sweep": at successive low points the sequence tries a second subtract; the target a(n-1)-n falls by 3 each time
active=False; n0=T0=lastb=lastn=0
sweeps=[]   # (start step, start target, end target, reason)
def close(reason,endb):
    sweeps.append((n0,T0,endb,reason))
for n in range(1,NMAX+1):
    b=prev-n
    if m1==1:                       # previous move was a subtract: this is an attempt at a second subtract
        if b>0:
            if active and n==lastn+2 and b==lastb-3: pass
            else:
                if active: close('broken',lastb)
                active=True; n0=n; T0=b
            lastb=b; lastn=n
            if not vis[b]:
                close('landed',b); active=False
        else:
            if active:
                close('bottom' if (n==lastn+2 and lastb<=3) else 'broken',lastb); active=False
    if b>0 and not vis[b]: v=b; mv=1
    else:
        v=prev+n; mv=2
        if v>=cap:
            while v>=cap: cap*=2
            vis.extend(bytes(cap-len(vis)))
    vis[v]=1; m1=mv; prev=v

print("=== K1. Sweeps: runs of attempted second subtracts whose target falls by 3 each time (%d steps)"%NMAX)
print("  total sweeps: %d"%len(sweeps))
for lo,hi in ((1<<10,1<<15),(1<<15,1<<20),(1<<20,NMAX)):
    S=[s for s in sweeps if lo<=s[0]<hi]
    if not S: continue
    r={}
    for s in S: r[s[3]]=r.get(s[3],0)+1
    ratio=sorted(s[1]/s[0] for s in S)
    q=lambda p: ratio[int(p*(len(ratio)-1))]
    print("  sweeps starting at n in [%d,%d): %d ; how they ended: %s"%(lo,hi,len(S),r))
    print("     starting target as a fraction of n: 10%% %.4f, median %.4f, 90%% %.4f ; share starting below n/100: %.1f%% ; below n/1000: %.1f%%"%(q(.1),q(.5),q(.9),100*sum(1 for x in ratio if x<0.01)/len(ratio),100*sum(1 for x in ratio if x<0.001)/len(ratio)))
    lens=sorted((s[1]-s[2])//3+1 for s in S)
    print("     targets tried per sweep: median %d, 90%% %d, longest %d"%(lens[len(lens)//2],lens[int(.9*(len(lens)-1))],lens[-1]))
bottom=[s for s in sweeps if s[3]=='bottom']
print("\n=== K2. Sweeps that ran all the way down to the floor without meeting an unvisited number")
cls={0:0,1:0,2:0}
for s in bottom: cls[s[1]%3]+=1
print("  count: %d ; by residue of their targets mod 3: %s"%(len(bottom),cls))
print("  the latest ones (start step, first target, residue mod 3, targets tried):")
for s in bottom[-14:]:
    print("     step %d, first target %d, residue %d, %d targets"%(s[0],s[1],s[1]%3,(s[1]-s[2])//3+1))
big=[s for s in bottom if s[0]>=LATE]
print("  of the sweeps starting after step %d: %d reached the floor ; their first targets: %s"%(LATE,len(big),[s[1] for s in big]))

print("\n=== K3. Where a sweep stops: the first unvisited number it meets")
landed=[s for s in sweeps if s[3]=='landed' and s[0]>=LATE]
dist=sorted((s[1]-s[2])//3+1 for s in landed)
if dist:
    print("  sweeps after step %d that ended by landing: %d ; targets tried before landing: median %d, 90%% %d, max %d"%(LATE,len(landed),dist[len(dist)//2],dist[int(.9*(len(dist)-1))],dist[-1]))
    low=sorted(s[2] for s in landed)
    print("  smallest numbers landed on by a second subtract after step %d: %s"%(LATE,low[:10]))

print("\n=== K4. Unvisited numbers up to %d after %d steps, by residue mod 3"%(KU,NMAX))
un=[k for k in range(1,KU+1) if not vis[k]]
c={0:0,1:0,2:0}
for k in un: c[k%3]+=1
print("  count %d ; by residue: %s"%(len(un),c))
for bound in (5000,20000,50000):
    u=[k for k in un if k<=bound]
    cc={0:0,1:0,2:0}
    for k in u: cc[k%3]+=1
    print("  up to %d: %d unvisited, by residue %s ; smallest in each residue: %s"%(bound,len(u),cc,{r:next((k for k in un if k%3==r),None) for r in (0,1,2)}))
known=[852655,930058,930557,964420,966052,966727,969194,971330,971626,971866,972275,972827,976367]
print("  residues mod 3 of the 13 smallest numbers still missing after 10^612 steps (from OEIS): %s"%[k%3 for k in known])
