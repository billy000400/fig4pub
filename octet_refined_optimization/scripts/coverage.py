"""Phase 2: QCD by pT-hat slice for the five methods, in the whole selection, in the alpha categories and in the final mass bins."""
from missing import *
if __name__=='__main__':
    S=[];A=[];B=[];U=[]
    for lab,k in five():
        P=get(k); n=np.stack([x.sum(1) for x in P.q],1).astype(int); tot=(WQ@n).sum()
        lev=[('all',n.sum(1),P.minsig)]+[(AL[c],n[:,c],0) for c in range(3)]
        for a,x,_ in lev:
            y=WQ*x; Y=y.sum(); mx=max((WQ[s] for s in range(20) if x[s]),default=0)
            for s in range(20):
                r=int(x[s]); S.append(dict(method=lab,alpha=a,pthat_slice_GeV=SL[s],events_available=int(NR[s]),pass_preselection=int(NP_[s]),raw_survivors=r,sumw=y[s],sumw2=y[s]*WQ[s],Neff=r,relative_uncertainty=1/math.sqrt(r) if r else None,yield_355fb=y[s],fraction_of_background=y[s]/Y,weight_per_event=WQ[s],one_event_fraction_of_background=WQ[s]/Y,zero_survivors=int(r==0),acceptance_after_preselection=r/NP_[s] if NP_[s] else None,
                    binomial_eps95_rows=eps95(NR[s]) if r==0 else None,yield95_rows=eps95(NR[s])*NR[s]*WQ[s] if r==0 else None,yield95_preselected=eps95(NP_[s])*NP_[s]*WQ[s] if r==0 and NP_[s] else None,yield95_over_background=eps95(NR[s])*NR[s]*WQ[s]/Y if r==0 else None))
            A.append(dict(method=lab,alpha=a,raw=int(x.sum()),yield_355fb=Y,sumw2=(y*WQ).sum(),Neff=Y*Y/(y*WQ).sum(),relative_uncertainty=math.sqrt((y*WQ).sum())/Y,slices_without_survivors=' '.join(SL[s] for s in range(20) if x[s]==0),largest_event_weight=mx,largest_event_fraction=mx/Y,yield_fraction_200_700=y[2:7].sum()/Y,raw_200_700=int(x[2:7].sum()),leading_slice=SL[int(np.argmax(y))],leading_slice_fraction=y.max()/Y,leading_slice_raw=int(x[np.argmax(y)])))
        E=P.g
        for c in range(3):
            for i,(u,v) in enumerate(E[c]):
                q=P.qs[c][:,i]; y=WQ*q; Y=P.b[c][i]; pop=[s for s in range(20) if q[s]]
                B.append(dict(method=lab,alpha=AL[c],bin=i+1,m_lo=FE[c][u],m_hi=FE[c][v],raw=int(P.n[c][i]),yield_355fb=Y,sumw2=P.v[c][i],Neff=Y*Y/P.v[c][i],relative_uncertainty=math.sqrt(P.v[c][i])/Y,slices_populated=len(pop),slices_without_survivors=' '.join(SL[s] for s in range(20) if q[s]==0),largest_event_weight=WQ[pop[0]],largest_event_fraction=WQ[pop[0]]/Y,**{f'signal_raw_m{m}':int(P.sr[c][j][i]) for j,m in enumerate(M)}))
        nz=[SL[s] for s in range(1,20) if n[s].sum()==0]; print(f'{lab:28s} empty slices {nz} | per alpha',[[SL[s] for s in range(1,20) if n[s,c]==0] for c in range(3)],'Neff',np.round(P.neff,1),'lead',[ (r['leading_slice'],round(r['leading_slice_fraction'],2),r['leading_slice_raw'],round(r['largest_event_fraction'],3)) for r in A if r['method']==lab])
    write('qcd_slice_coverage.csv',S); write('qcd_statistics_by_alpha.csv',A); write('qcd_statistics_by_mass_bin.csv',B)
    R=[]
    for lab in dict.fromkeys(r['method'] for r in B):
        x=[r for r in B if r['method']==lab]; e=np.array([r['Neff'] for r in x]); y=np.array([r['yield_355fb'] for r in x]); R.append(dict(method=lab,bins=len(x),bins_Neff_below_4=int((e<4*(1-1e-9)).sum()),bins_Neff_below_10=int((e<10).sum()),bins_with_one_raw_event=sum(r['raw']==1 for r in x),yield_fraction_in_bins_Neff_below_4=y[e<4].sum()/y.sum(),yield_fraction_in_bins_Neff_below_10=y[e<10].sum()/y.sum(),median_bin_Neff=float(np.median(e)))); print(R[-1])
    write('qcd_bin_population_summary.csv',R)
