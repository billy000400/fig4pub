"""Phase 1, step 1: approximate objective of every new candidate, and the list of candidates that need Combine."""
from shared import *; from concurrent.futures import ProcessPoolExecutor; import multiprocessing as mp
def ap(a): return approx(a[0],frozen=a[1])
def many(T,n=8,frozen=False):
    ch=[list(range(len(T)))[i::32] for i in range(32)]; ch=[c for c in ch if c]; o=[None]*len(T)
    with ProcessPoolExecutor(n) as ex:
        for c,v in zip(ch,ex.map(ap,[([T[i] for i in c],frozen) for c in ch])):
            for i,x in zip(c,v): o[i]=x
    return o
AX=[[1.2,1.4,1.6,1.8,2.,2.2,2.5,3.,3.5,INF],[0.,.3,.5,.6,.7,.8,.85,.9,.95]]
def strategy(st,a):
    """candidates; the classification optimization contains every assignment-only selection"""
    return [k for k in KEYS if k[0]==a and (st or not k[1][2])]
def neighbours(k,st):
    K={x[1] for x in strategy(st,k[0])}; o=[]
    for i in range(3):
        ax=sorted({p[i] for p in K if all(p[j]==k[1][j] for j in range(3) if j!=i)}); j=ax.index(k[1][i]); o+=[tuple(ax[j+d] if x==i else k[1][x] for x in range(3)) for d in(-2,-1,1,2) if 0<=j+d<len(ax)]
    return [(k[0],p) for p in o]
if __name__=='__main__':
    mp.set_start_method('fork'); new=[k for k in KEYS if k not in OLD]; J={k:APP[k] for k in new if np.isfinite(APP.get(k,INF))}; run=[k for k in new if k not in APP and pt(k).valid and pt(k).minsig>0]; J.update({k:gm(l) for k,l in zip(run,many([nominal_pack(k) for k in run]))} if run else {})
    with open(DATA/'approximate_objectives.csv','w') as f:
        f.write('architecture,dR_max,DP_min,PS_min,J_approx_pb\n')
        for k in new: f.write(f"{k[0]},{k[1][0]},{k[1][1]},{k[1][2]},{J[k]:.8g}\n" if k in J else f"{k[0]},{k[1][0]},{k[1][1]},{k[1][2]},\n"); APP[k]=J.get(k,INF)
    C0._P.clear(); need=set()
    for st in(0,1):
        for a in ARCH:
            E=sorted([k for k in strategy(st,a) if ok(k,25)],key=lambda k:pt(k).J); b=pt(E[0]).J; near=[k for k in E if pt(k).Ja<1.06*b]; nb=[n for n in neighbours(E[0],st) if pt(n).valid and pt(n).minsig>0]
            print('classification' if st else 'assignment',a,'eligible',len(E),'best',[(name(k[1]),round(pt(k).J,5),'C' if pt(k).Jc else 'a',pt(k).minsig,np.round(pt(k).neff,1).tolist()) for k in E[:6]],'within 6%',len(near)); need|={k for k in near+nb if pt(k).Jc is None}
    # equivalent candidates for the other architecture, when technically valid
    print('need Combine',len(need),collections.Counter(k[0] for k in need)); (OUT/'data'/'_need.txt').write_text('\n'.join(repr(k) for k in sorted(need,key=str)))
