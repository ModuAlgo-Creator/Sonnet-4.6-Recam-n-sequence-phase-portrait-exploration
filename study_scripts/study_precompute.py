"""First-visit data for Recaman's sequence.

usage: python study_precompute.py [steps] [largest_integer] [time_limit_seconds] [output_file]
defaults: 50,000,000 steps, integers 0..500,000, 480 seconds, first_visit_data.json

For every integer k up to the limit that the run visits, records the step of its first visit and
whether that step was a subtract ("S") or an add ("A"). A first visit can never be a revisit.
"""
import sys, time
from array import array

STEPS=int(float(sys.argv[1])) if len(sys.argv)>1 else 50000000
K=int(float(sys.argv[2])) if len(sys.argv)>2 else 500000
LIMIT=float(sys.argv[3]) if len(sys.argv)>3 else 480.0
OUT=sys.argv[4] if len(sys.argv)>4 else "first_visit_data.json"

t0=time.time()
cap=1<<22
vis=bytearray(cap); vis[0]=1
first=array('q',[-1])*(K+1); first[0]=0
kind=bytearray(K+1)            # 0 = start, 1 = subtract, 2 = add
prev=0; n=0; CHUNK=1<<20
done=False
while not done:
    stop=min(STEPS,n+CHUNK)
    for n in range(n+1,stop+1):
        b=prev-n
        if b>0 and not vis[b]:
            v=b
            if v<=K: first[v]=n; kind[v]=1
        else:
            v=prev+n
            if v>=cap:
                while v>=cap: cap*=2
                vis.extend(bytes(cap-len(vis)))
            if v<=K and not vis[v]: first[v]=n; kind[v]=2
        vis[v]=1; prev=v
    if n>=STEPS: done=True
    elif time.time()-t0>LIMIT: done=True
elapsed=time.time()-t0

visited=[k for k in range(K+1) if first[k]>=0]
unvisited=[k for k in range(K+1) if first[k]<0]
letter={0:"A",1:"S",2:"A"}
with open(OUT,"w",encoding="ascii") as fh:
    fh.write('{"n":%d,"data":['%n)
    fh.write(",".join('[%d,%d,"%s"]'%(k,first[k],letter[kind[k]]) for k in visited))
    fh.write("]}")

print("steps run: %d in %.0f seconds (stopped by %s)"%(n,elapsed,"step target" if n>=STEPS else "time limit"))
print("integers 0..%d: visited %d, still unvisited %d"%(K,len(visited),len(unvisited)))
print("first visit by subtract: %d ; by add: %d ; the start (0): 1"%(sum(1 for k in visited if kind[k]==1),sum(1 for k in visited if kind[k]==2)))
late=max(visited,key=lambda k:first[k])
print("largest step needed for a visited integer in range: step %d, to reach %d"%(first[late],late))
for thr in (10000,100000,1000000,10000000):
    print("  first visited after step %d: %d integers"%(thr,sum(1 for k in visited if first[k]>thr)))
for bound in (1000,10000,100000,200000,500000):
    if bound<=K:
        u=[k for k in unvisited if k<=bound]
        print("  unvisited up to %d: %d%s"%(bound,len(u),(" ; smallest: %s"%u[:8]) if u else ""))
top=sorted(visited,key=lambda k:-first[k])[:10]
print("ten latest arrivals (integer at step): "+", ".join("%d at %d"%(k,first[k]) for k in top))
ratio=sorted(visited[1:],key=lambda k:-first[k]/k)[:10]
print("ten latest relative to their size (integer at step, step/integer): "+", ".join("%d at %d (x%.0f)"%(k,first[k],first[k]/k) for k in ratio))
