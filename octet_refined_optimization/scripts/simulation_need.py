"""How much more QCD simulation each slice would need (estimate). Target: relative statistical uncertainty of a category yield of 10%, shared equally by the slices that contribute, and for slices without survivors a 95% bound below 10% of the category yield.
Yields: simulated where a slice has survivors, extrapolated (carried slope) where it has none."""
from missing import *
if __name__=='__main__':
    rows=[]
    for lab,k in five():
        P=get(k); n=np.stack([x.sum(1) for x in P.q],1); Y=extrapolated(k,'carried slope')
        for c in range(3):
            y=WQ*n[:,c]; B=(y+Y[:,c]).sum(); act=[s for s in range(1,20) if (y+Y[:,c])[s]>.005*B]
            for s in range(1,20):
                t=(y+Y[:,c])[s]; stat=WQ[s]*t/(.01/len(act)*B*B) if s in act else 0; emp=3*WQ[s]/(.1*B) if n[s,c]==0 else 0
                rows.append(dict(method=lab,alpha=AL[c],pthat_slice_GeV=SL[s],raw_survivors=int(n[s,c]),weight_per_event=WQ[s],yield_used=t,yield_is='simulated' if n[s,c] else 'extrapolated',category_yield=B,expected_raw_events_now=t/WQ[s],factor_for_statistics=stat,factor_for_empty_slice_bound=emp,events_now_after_filter=int(NR[s])))
    write('qcd_simulation_need.csv',rows)
    for lab in [l for l,_ in five()][1:]:
        for c in AL: print(lab,c,[(r['pthat_slice_GeV'],r['raw_survivors'],round(r['yield_used'],2),'x%.1f'%r['factor_for_statistics'],'x%.0f'%r['factor_for_empty_slice_bound'] if r['factor_for_empty_slice_bound'] else '') for r in rows if r['method']==lab and r['alpha']==c and r['pthat_slice_GeV'] in SL[1:9]])
