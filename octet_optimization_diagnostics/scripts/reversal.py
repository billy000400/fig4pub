"""Section 4: tables behind the change of the architecture ranking, nesting check, missing-slice coverage."""
from common import *; from qcd_extrapolation import filled
def info(k):
    P=pt(k); q=[x.sum() for x in P.n]; b=[x.sum() for x in P.b]; s=np.array([sum(P.s[c][j].sum() for c in range(3)) for j in range(11)]); N0=np.array([49945,49970,49981,49988,49992,49993,49995,49996,49997,49998,49998])
    d=dict(cut(k),J_pb=P.J,J_frozen_pb=gm(combine(k,'frozen')) if combine(k,'frozen') is not None else None,min_signal_Neff=P.minsig,min_QCD_Neff=P.minneff,limiting_alpha=AL[int(np.argmin(P.neff))],qcd_eff_of_generated_weighted=sum(b)/float(WQ.sum()*19.62e6))
    F=filled(k) if k[1][2]>=.98 else None
    for c in range(3): d.update({f'QCD_raw_{AL[c]}':int(q[c]),f'QCD_Neff_{AL[c]}':P.neff[c],f'QCD_yield_{AL[c]}':b[c],f'QCD_rel_unc_{AL[c]}':1/math.sqrt(P.neff[c]) if P.neff[c] else None,f'largest_event_share_{AL[c]}':float(WQ[P.q[c].sum(1)>0].max()/b[c]) if b[c] else None,f'largest_event_share_sumw2_{AL[c]}':float(WQ[P.q[c].sum(1)>0].max()**2/P.v[c].sum()) if b[c] else None,f'heaviest_populated_slice_{AL[c]}':SL[int(np.flatnonzero(P.q[c].sum(1)>0)[0])] if b[c] else None})
    if F is not None:
        for c in range(3):
            y=WQ*F[:,c].sum(1); z=P.q[c].sum(1)==0; d[f'filled_yield_{AL[c]}']=float(y.sum()); d[f'filled_yield_from_empty_slices_{AL[c]}']=float(y[z].sum()/max(y.sum(),1e-30))
    d.update({f'signal_raw_{m}':int(s[j]) for j,m in enumerate(M)}); d.update({f'signal_eff_{m}':s[j]/N0[j] for j,m in enumerate(M)}); return d
if __name__=='__main__':
    R=[]
    for t in(0,5,10,12,15,20,25,30,45):
        for a in ARCH:
            E=sorted([pt(k) for k in pts(1,a) if ok(k,25,t) and np.isfinite(pt(k).J)],key=lambda p:p.J); R.append(dict(min_QCD_Neff_required=t,eligible=len(E),**info(E[0].k)))
        print(t,name(IX and [k for k in KEYS if k==(R[-2]['architecture'],(3.0 if R[-2]['dR_max']==3 else R[-2]['dR_max'],0. if R[-2]['DP_min']=='none' else R[-2]['DP_min'],R[-2]['PS_min']))][0][1]),R[-2]['J_pb'],name((R[-1]['dR_max'],0. if R[-1]['DP_min']=='none' else R[-1]['DP_min'],R[-1]['PS_min'])),R[-1]['J_pb'],'ratio',R[-2]['J_pb']/R[-1]['J_pb'])
    write('ranking_reversal_points.csv',R)
    X=[(PW,(3.5,.5,.9995)),(PW,(3.5,.3,.998)),(PW,(3.5,.3,.999)),(O,(3.,.3,.99995)),(O,(3.,0.,.9999)),(O,(3.,.3,.9998))]; W=[info(k) for k in X]; write('tight_versus_loose_points.csv',W)
    for d in W: print(d['architecture'][:4],d['dR_max'],d['DP_min'],d['PS_min'],'J',d['J_pb'],[(AL[c],d[f'QCD_raw_{AL[c]}'],round(d[f'QCD_Neff_{AL[c]}'],1),round(d[f'QCD_yield_{AL[c]}'],1),'filled',round(d[f'filled_yield_{AL[c]}'],1),'emptyslice %.2f'%d[f'filled_yield_from_empty_slices_{AL[c]}'],'maxw %.2f'%d[f'largest_event_share_{AL[c]}'],d[f'heaviest_populated_slice_{AL[c]}']) for c in range(3)],'sig',[d[f'signal_raw_{m}'] for m in M])
    # envelope
    env=[]
    for k in KEYS:
        P=pt(k)
        if k[1][2] and P.valid and P.minsig>0 and np.isfinite(P.J): env.append(dict(cut(k),min_QCD_Neff=P.minneff,global_QCD_Neff=float(sum(b.sum() for b in P.b)**2/sum(v.sum() for v in P.v)),min_signal_Neff=P.minsig,J_pb=P.J,source='Combine' if P.Jc else 'approximate'))
    write('J_versus_min_QCD_Neff.csv',env)
    # Same numerical point
    same=[]
    for p in sorted({k[1] for k in KEYS if k[1][2]}):
        x,y=pt((O,p)),pt((PW,p))
        if x.valid and y.valid and x.minsig>=25 and y.minsig>=25 and np.isfinite(x.J) and np.isfinite(y.J): same.append(dict(cut((O,p)),J_original=x.J,J_pairwise=y.J,ratio=x.J/y.J,min_QCD_Neff_original=x.minneff,min_QCD_Neff_pairwise=y.minneff,QCD_yield_ratio=sum(b.sum() for b in x.b)/sum(b.sum() for b in y.b)))
    for s in same: s.pop('architecture')
    write('identical_numerical_points.csv',same); print('identical points',len(same),'ratio O/P median',np.median([s['ratio'] for s in same]),'min',min(s['ratio'] for s in same),'max',max(s['ratio'] for s in same),'pairwise better',sum(s['ratio']>1 for s in same))
    # nesting
    ne=[]
    for a in ARCH:
        for p in sorted({k[1][:2] for k in pts(0,a)}):
            z=pt((a,p+(0.,))); C=[pt((a,p+(x,))) for x in(.9,.95,.98,.99,.995,.998,.999,.9995,.9998,.9999,.99995,.99998) if (a,p+(x,)) in IX]
            for t in(0,25):
                g=lambda P:P.valid and P.minsig>=25 and P.minneff>=t and np.isfinite(P.J); c=[P for P in C if g(P)]
                ne.append(dict(architecture=a,dR_max=p[0],DP_min=p[1] or 'none',QCD_Neff_required=t,J_no_classifier=z.J if g(z) else None,classifier_points_available=len(C),best_classifier_J=min((P.J for P in c),default=None),best_PS=min(c,key=lambda P:P.J).k[1][2] if c else None))
    write('nesting_check.csv',ne); b=[r for r in ne if r['J_no_classifier'] and r['best_classifier_J']]; print('nesting rows',len(b),'classifier worse than no classifier:',[(r['architecture'][:4],r['dR_max'],r['DP_min'],r['QCD_Neff_required'],round(r['J_no_classifier'],4),round(r['best_classifier_J'],4),r['best_PS']) for r in b if r['best_classifier_J']>r['J_no_classifier']],'no classifier eligible but no classifier point eligible',[(r['architecture'][:4],r['dR_max'],r['DP_min'],r['QCD_Neff_required']) for r in ne if r['J_no_classifier'] and not r['best_classifier_J'] and r['classifier_points_available']])
