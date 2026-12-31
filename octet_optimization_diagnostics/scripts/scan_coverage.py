"""Section 2: what was scanned, where the holes are, and what surrounds each optimum."""
from common import *; import itertools
rows=[]; miss=[]
AX={b:[sorted({k[1][i] for k in KEYS if bool(k[1][2])==bool(b)}) for i in range(3)] for b in(0,1)}
for b in(0,1): print('branch',b,AX[b],'product',np.prod([len(x) for x in AX[b]]))
for b in(0,1):
    for a in ARCH:
        K=pts(b,a); P=[pt(k) for k in K]; full=set(itertools.product(*AX[b])); have={k[1] for k in K}
        nv=[p for p in P if not p.valid]; v=[p for p in P if p.valid]; ap=[p for p in v if np.isfinite(p.Ja)]
        rows.append(dict(branch='classification' if b else 'assignment_only',architecture=a,cartesian_product=len(full),not_evaluated=len(full-have),evaluated_at_event_level=len(K),empty_QCD_category=len(nv),valid_templates=len(v),
          zero_signal_at_some_mass=sum(p.minsig==0 for p in v),approximate_likelihood=len(ap),combine_nominal=sum(p.Jc is not None for p in P),combine_frozen=sum(combine(k,'frozen') is not None for k in K),
          fail_signal_Neff_25=sum(p.minsig<25 for p in v),pass_signal_fail_QCD_Neff_25=sum(p.minsig>=25 and p.minneff<25 for p in v),fail_QCD_Neff_25_total=sum(p.minneff<25 for p in v),pass_both=sum(p.minsig>=25 and p.minneff>=25 for p in v),pass_both_with_combine=sum(p.minsig>=25 and p.minneff>=25 and p.Jc is not None for p in v)))
        if a==O: miss+=[dict(branch=rows[-1]['branch'],dR_max='none' if math.isinf(p[0]) else p[0],DP_min=p[1] or 'none',PS_min=p[2] or 'none',missing_for='both') for p in sorted(full-have)]
        assert have=={k[1] for k in pts(b,ARCH[1])}
for r in rows: print(r)
write('scan_coverage_summary.csv',rows); write('scan_missing_configurations.csv',miss)
al=[]
for k in KEYS:
    p=pt(k); al.append(dict(cut(k),status='empty QCD category' if not p.valid else 'no signal at some mass' if p.minsig==0 else 'Combine' if p.Jc else 'approximate likelihood',J_combine_pb=p.Jc,J_approx_pb=p.Ja if np.isfinite(p.Ja) else None,min_signal_Neff=p.minsig,min_QCD_Neff=p.minneff,min_QCD_Neff_alpha=AL[int(np.argmin(p.neff))]))
write('scan_all_configurations.csv',al)
nb=[]
for tag,R in(('signal-only',SIGONLY),('signal+QCD',JOINT)):
    for (b,a),q in R.items():
        c=pt((a,q))
        for i in range(3):
            if b==0 and i==2: continue
            ax=AX[b][i]; j=ax.index(q[i])
            for st in(-1,1):
                n=ax[j+st] if 0<=j+st<len(ax) else None; t=list(q); d=dict(criterion=tag,branch='classification' if b else 'assignment_only',architecture=a,optimum=name(q),J_pb=c.J,axis=['dR','DP','PS'][i],direction=st)
                if n is None: d['status']='edge of the tested axis'
                else:
                    t[i]=n; t=tuple(t); d['neighbour']=name(t); 
                    if (a,t) not in IX: d['status']='not evaluated'
                    else:
                        x=pt((a,t)); d.update(status='empty QCD category' if not x.valid else ('Combine' if x.Jc else 'approximate') ,J_neighbour_pb=x.J if np.isfinite(x.J) else None,J_ratio=x.J/c.J if np.isfinite(x.J) else None,min_signal_Neff=x.minsig,min_QCD_Neff=x.minneff,QCD_yield=sum(y.sum() for y in x.b),eligible_signal=x.valid and x.minsig>=25,eligible_both=x.valid and x.minsig>=25 and x.minneff>=25)
                nb.append(d)
write('scan_neighbourhoods.csv',nb)
for d in nb: print(d['criterion'][:7],d['architecture'][:4],d['optimum'],d['axis'],d.get('neighbour'),d['status'],'ratio',d.get('J_ratio') and round(d['J_ratio'],3),'sig',d.get('min_signal_Neff'),'bkg',d.get('min_QCD_Neff') and round(d['min_QCD_Neff'],1))
for a in ARCH:
    for s_,b_ in((0,0),(25,0),(25,25)):
        for br in(0,1):
            E=sorted([pt(k) for k in pts(br,a) if ok(k,s_,b_) and np.isfinite(pt(k).J)],key=lambda p:p.J); print(a,br,s_,b_,len(E),'within 5%:',sum(p.J<1.05*E[0].J for p in E),'10%:',sum(p.J<1.1*E[0].J for p in E),[(name(p.k[1]),round(p.J/E[0].J,3),round(p.minneff,1)) for p in E[:6]])
