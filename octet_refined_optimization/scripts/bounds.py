"""Phase 3.4 A: 95% binomial bound for every (slice, category) without survivors, and its effect on the limits one at a time (approximate likelihood)."""
from missing import *; from screen import many; import multiprocessing as mp
if __name__=='__main__':
    mp.set_start_method('fork'); T=[];K=[];rows=[]
    for lab,k in five():
        P=get(k); n=np.stack([x.sum(1) for x in P.q],1); T.append(nominal_pack(k)); K.append((lab,None))
        for c in range(3):
            for s in range(1,20):
                if n[s,c]==0 and WQ[s]*3>.002*P.b[c].sum():
                    Y=np.zeros((20,3)); Y[s,c]=NR[s]*eps95(NR[s])*WQ[s]; B,V=with_addition(k,Y,mcstat=False); T.append(pack(B,V,P.sr)); K.append((lab,(s,c,Y[s,c],P.b[c].sum())))
    L=many(T); F=many(T,frozen=True); b={l:x for (l,t),x in zip(K,L) if t is None}; bf={l:x for (l,t),x in zip(K,F) if t is None}
    for (l,t),x,xf in zip(K,L,F):
        if t: s,c,y,bg=t; r=x/b[l]; rows.append(dict(method=l,pthat_slice_GeV=SL[s],alpha=AL[c],events_available=int(NR[s]),eps95=eps95(NR[s]),yield95=y,simulated_background_in_category=bg,yield95_over_background=y/bg,J_ratio=gm(r),J_ratio_MC_statistics_frozen=gm(xf/bf[l]),largest_limit_ratio=r.max(),at_mass_GeV=M[int(r.argmax())]))
    write('missing_slice_bounds_by_category.csv',rows)
    for r in sorted(rows,key=lambda r:-r['J_ratio'])[:14]: print(r['method'],r['pthat_slice_GeV'],r['alpha'],'%.3g over %.3g'%(r['yield95'],r['simulated_background_in_category']),round(r['J_ratio'],3),round(r['largest_limit_ratio'],2),r['at_mass_GeV'])
