"""Yellow against cyan: the final colour of every cell in the Life grid.

usage: python study_l.py [steps]
State of each number: 1 = first reached by a subtract (orange), 2 = first reached by an add (cyan),
+4 once an add has landed on it again (yellow), +8 if that happened two or more times.
"""
import sys, time
STEPS=int(float(sys.argv[1])) if len(sys.argv)>1 else 100000000
t0=time.time()
cap=1<<22
st=bytearray(cap); st[0]=1
prev=0; rev=0; late_yellow=0; third={}
# checkpoints: how many cyan cells below n are still cyan when the sequence passes step n
for n in range(1,STEPS+1):
    b=prev-n
    if b>0 and not st[b]:
        v=b; st[v]=1
    else:
        v=prev+n
        if v>=cap:
            while v>=cap: cap*=2
            st.extend(bytes(cap-len(st)))
        s=st[v]
        if s==0: st[v]=2
        else:
            rev+=1
            if v<n: late_yellow+=1          # an add landing below the current step: should be impossible
            if s&4:
                st[v]=s|8
                if s&8: third[v]=third.get(v,3)+1
            else: st[v]=s|4
    prev=v
N=STEPS
print("steps: %d in %.0f s ; adds that landed on a coloured cell (yellow paints): %d"%(N,time.time()-t0,rev))
print("yellow paints that landed on a cell below the current step number: %d  (the rule says this must be 0)"%late_yellow)
print("most times any single number was landed on: %d"%(max(third.values()) if third else (3 if any(True for _ in [0] if st.count(13)+st.count(14)) else 2)))
print("\nFinal colours of cells k < N, by doubling range of k. For these cells yellow can never arrive later.")
print("  range | orange kept | orange turned yellow | cyan kept | cyan turned yellow | still black | share of cyan that turned yellow | share of orange that turned yellow | yellow share of all coloured")
tot=[0]*5
lo=1024
def tally(lo,hi):
    seg=st[lo:hi]
    o=seg.count(1); c=seg.count(2); oy=seg.count(5)+seg.count(13); cy=seg.count(6)+seg.count(14); bl=seg.count(0)
    return o,oy,c,cy,bl
while lo<N:
    hi=min(2*lo,N)
    o,oy,c,cy,bl=tally(lo,hi)
    for i,x in enumerate((o,oy,c,cy,bl)): tot[i]+=x
    col=o+oy+c+cy
    print("  [%d,%d): %d | %d | %d | %d | %d | %.1f%% | %.1f%% | %.1f%%"%(lo,hi,o,oy,c,cy,bl,100*cy/max(c+cy,1),100*oy/max(o+oy,1),100*(oy+cy)/max(col,1)))
    lo=hi
o,oy,c,cy,bl=tot
print("  all k in [1024,%d): orange kept %d, orange->yellow %d, cyan kept %d, cyan->yellow %d, black %d"%(N,o,oy,c,cy,bl))
print("  share of cyan that turned yellow: %.2f%% ; share of orange that turned yellow: %.2f%%"%(100*cy/(c+cy),100*oy/(o+oy)))
print("  of all coloured cells: orange %.1f%%, cyan %.1f%%, yellow %.1f%% ; black share of all cells %.1f%%"%(100*o/(o+oy+c+cy),100*c/(o+oy+c+cy),100*(oy+cy)/(o+oy+c+cy),100*bl/(o+oy+c+cy+bl)))
print("\nCells k < N landed on three or more times: %d ; numbers anywhere landed on four or more times: %d"%(st[:N].count(13)+st[:N].count(14),len(third)))
print("\nThe frontier: cells k >= N, where yellow can still arrive")
o,oy,c,cy,bl=tally(N,min(len(st),8*N))
print("  [%d, %d): orange %d, orange->yellow %d, cyan %d, cyan->yellow %d (black not counted)"%(N,min(len(st),8*N),o,oy,c,cy))
