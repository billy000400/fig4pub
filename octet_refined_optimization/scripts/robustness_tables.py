"""Phase 3 summaries from robustness_limits_all_variants.csv and combine limits."""
from cards import *; from variants import rebin; from missing import *
F=five(); LB=[l for l,_ in F]; V=collections.defaultdict(dict)
for r in csv.DictReader(open(OUT/'robustness_limits_all_variants.csv')): V[r['method'],r['variant'],r['mc_statistics']][int(r['mass_GeV'])]=float(r['median_limit_pb'])
def L(l,v,mc='profiled'): d=V.get((l,v,mc),{}); return np.array([d.get(m,np.nan) for m in M])
def J(l,v,mc='profiled'): x=L(l,v,mc); return gm(x) if np.isfinite(x).all() else None
if __name__=='__main__':
    for l,k in F: assert np.allclose(L(l,'nominal'),combine(k),rtol=1e-6),l
    T=[('nominal','nominal','profiled'),('signal MC statistics removed','no_signal_mcstat','profiled'),('QCD MC statistics negligible','qcd_mcstat_1e-4','profiled'),('all MC statistics frozen','nominal','frozen')]
    nf=[];sm=[]
    for t,v,mc in T:
        j={l:J(l,v,mc) for l in LB}
        for l in LB: x=L(l,v,mc); nf.append(dict(method=l,treatment=t,J_pb=j[l],nominal_over_this=J(l,'nominal')/j[l],improvement_over_cms=j[LB[0]]/j[l],**{f'limit_m{m}_pb':y for m,y in zip(M,x)},**{f'nominal_over_this_m{m}':y for m,y in zip(M,L(l,'nominal')/x)}))
    write('mc_statistics_comparison.csv',nf)
    def ratios(tag,f):
        j=[f(l) for l in LB]; c,oa,pa,oc,pc=j; q=lambda a,b:a/b if a and b else None
        sm.append(dict(scenario=tag,J_cms=c,J_original_assignment=oa,J_pairwise_assignment=pa,J_original_classification=oc,J_pairwise_classification=pc,cms_over_original_assignment=q(c,oa),cms_over_pairwise_assignment=q(c,pa),cms_over_original_classification=q(c,oc),cms_over_pairwise_classification=q(c,pc),original_over_pairwise_assignment=q(oa,pa),original_over_pairwise_classification=q(oc,pc),classification_gain_original=q(oa,oc),classification_gain_pairwise=q(pa,pc)))
    for t,v,mc in T: ratios(t,lambda l:J(l,v,mc))
    has=lambda l,v:(l,v,'profiled') in V
    for t,v in [(f'without alpha {AL[c]}',f'without_{CH[c]}') for c in range(3)]+[('bins with QCD N_eff >= 4','bins_qcd_neff4')]:
        for mc in('profiled','frozen'): ratios(t+(', frozen' if mc=='frozen' else ''),lambda l:J(l,v,mc))
    for t,v in (('missing slices extrapolated, carried slope','fill_carried_slope'),('missing slices extrapolated, free slope','fill_free_slope'),('missing slices extrapolated, constant retention','fill_constant')):
        w=v.replace('fill_','fillsim_'); ratios(t,lambda l:J(l,w if has(l,w) else 'fillsim_carried_slope')); ratios(t+', frozen',lambda l:J(l,v if has(l,v) else 'fill_carried_slope','frozen')); ratios(t+', with statistical error of the addition',lambda l:J(l,v if has(l,v) else 'fill_carried_slope'))
    for s in('100-200','200-300','300-400'):
        ratios(f'95% bound in slice {s} where it is empty',lambda l:J(l,f'boundsim95_{s}' if has(l,f'boundsim95_{s}') else 'nominal')); ratios(f'95% bound in slice {s} where it is empty, frozen',lambda l:J(l,f'bound95_{s}' if has(l,f'bound95_{s}') else 'nominal','frozen')); ratios(f'95% bound in slice {s} where it is empty, with statistical error of the addition',lambda l:J(l,f'bound95_{s}' if has(l,f'bound95_{s}') else 'nominal'))
    write('robustness_summary.csv',sm)
    lo=[]
    for l,k in F:
        for c in range(3):
            for mc in('profiled','frozen'):
                x=L(l,f'without_{CH[c]}',mc); n=L(l,'nominal',mc); i=x/n-1; un=[m for m,y in zip(M,x) if not np.isfinite(y)]; lo.append(dict(method=l,removed_alpha=AL[c],mc_statistics=mc,geometric_mean_impact=gm(x)/gm(n)-1 if not un else None,masses_without_a_limit=' '.join(map(str,un)),**{f'impact_m{m}':y if np.isfinite(y) else None for m,y in zip(M,i)},QCD_Neff_removed=get(k).neff[c],zero_signal_masses_in_removed=' '.join(str(m) for j,m in enumerate(M) if get(k).sr[c][j].sum()==0)))
    write('leave_one_alpha_out.csv',lo)
    ab=[]
    for l,k in F:
        P=get(k); R=rebin(P)
        for c in range(3):
            e=R[1][c]**2/R[2][c]; ab.append(dict(method=l,alpha=AL[c],bins_nominal=len(P.b[c]),bins_alternative=len(R[1][c]),min_bin_Neff_nominal=float((P.b[c]**2/P.v[c]).min()),min_bin_Neff_alternative=float(e.min()),requirement_met=int(e.min()>=4*(1-1e-9)),edges_GeV=' '.join('%g'%x for x in R[0][c]),J_nominal_pb=J(l,'nominal'),J_alternative_pb=J(l,'bins_qcd_neff4'),J_ratio=J(l,'bins_qcd_neff4')/J(l,'nominal'),J_ratio_frozen=J(l,'bins_qcd_neff4','frozen')/J(l,'nominal','frozen'),**{f'limit_ratio_m{m}':y for m,y in zip(M,L(l,'bins_qcd_neff4')/L(l,'nominal'))}))
    write('alternative_binning.csv',ab)
    ms=[]
    for l,k in F:
        for (a,v,mc),_ in V.items():
            if a==l and(v.startswith('fill') or v.startswith('bound')):
                Y=extrapolated(k,v.split('_',1)[1].replace('_',' ')) if v.startswith('fill') else None; x=L(l,v,mc)/L(l,'nominal',mc); ms.append(dict(method=l,addition=v,mc_statistics=mc,added_yield=float(Y.sum()) if Y is not None else None,nominal_yield=float(sum(b.sum() for b in get(k).b)),J_ratio=gm(x),**{f'limit_ratio_m{m}':y for m,y in zip(M,x)}))
    write('missing_slice_limits.csv',ms)
    kz=[]
    for l,k in F:
        if has(l,'keep_zero_signal_categories'):
            for mc in('profiled','frozen'): x=L(l,'keep_zero_signal_categories',mc)/L(l,'nominal',mc); kz.append(dict(method=l,mc_statistics=mc,J_ratio=gm(x),**{f'limit_ratio_m{m}':y for m,y in zip(M,x)}))
    write('zero_signal_category_treatment.csv',kz)
    ev=[]; T={(r['method'],r['pthat_slice_GeV'],AL.index(r['alpha']),r['m_lo']):r for r in csv.DictReader(open(OUT/'single_event_removal.csv'))}
    for l,k in F:
        for (a,v,mc),_ in V.items():
            if a==l and v.startswith('noevent'):
                _x,s,c,f=v.split('_'); r=T[l,s,int(c),'%g'%FE[int(c)][int(f)]]; x=L(l,v)/L(l,'nominal')-1; ev.append(dict(method=l,pthat_slice_GeV=s,alpha=AL[int(c)],m_lo=r['m_lo'],m_hi=r['m_hi'],weight=r['weight'],J_change_combine=gm(x+1)-1,J_change_approx=float(r['J_change']),**{f'change_m{m}':y for m,y in zip(M,x)}))
    write('single_event_removal_combine.csv',ev)
    for r in ev: print(r['method'],r['pthat_slice_GeV'],r['alpha'],r['m_lo'],round(r['J_change_combine'],4),round(r['J_change_approx'],4),round(r['change_m500'],3))
    for r in sm: print(r['scenario'],[None if r[x] is None else round(r[x],3) for x in list(r)[6:]])
    for r in lo:
        if r['mc_statistics']=='profiled': print(r['method'],r['removed_alpha'],r['geometric_mean_impact'] and round(r['geometric_mean_impact'],3),r['masses_without_a_limit'],r['impact_m500'])
    for r in ab: print(r['method'],r['alpha'],r['bins_nominal'],r['bins_alternative'],round(r['min_bin_Neff_alternative'],2),r['requirement_met'],round(r['J_ratio'],4),round(r['J_ratio_frozen'],4),round(r['limit_ratio_m500'],3))
    for r in ms: print(r['method'],r['addition'],r['mc_statistics'],r['added_yield'] and round(r['added_yield'],1),round(r['nominal_yield'],1),round(r['J_ratio'],3))
    print(kz)
