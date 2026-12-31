"""Complete candidate table, eligibility, comparison of prescriptions (A, B, C), boundaries, local stability (Phase 1.5 and 3.7)."""
from shared import *; from screen import strategy
def status(k):
    p=pt(k)
    if not p.valid: return 'no valid likelihood: empty QCD category '+' '.join(AL[c] for c in range(3) if not p.g[c])
    if p.minsig==0: return 'no valid likelihood: no signal at '+' '.join(str(m) for m,n in zip(M,p.nsig) if n==0)+' GeV'
    if p.minsig<25: return 'rejected: signal N_eff below 25'
    return 'eligible'
def concern(p):
    o=[]
    if p.valid:
        x=[AL[c] for c in range(3) if p.neff[c]<10]; o+=['QCD N_eff<10 in '+' '.join(x)] if x else []
        n=p.q[0].sum(1)+p.q[1].sum(1)+p.q[2].sum(1); e=[SL[s] for s in range(2,7) if n[s]==0]; o+=['no survivors in slices '+' '.join(e)] if e else []
    return '; '.join(o)
if __name__=='__main__':
    al=[]
    for k in KEYS:
        p=pt(k); y=sum(b.sum() for b in p.b) if p.valid else None; al.append(dict(strategy='classification' if k[1][2] else 'assignment_only',**cut(k),grid='earlier' if k in OLD else 'refined',status=status(k),reliability_note=concern(p),J_combine_pb=p.Jc,J_approx_pb=p.Ja if np.isfinite(p.Ja) else None,value_source='Combine' if p.Jc else 'approximate' if np.isfinite(p.Ja) else 'none',min_signal_Neff=p.minsig,**{f'QCD_Neff_{AL[c]}':p.neff[c] for c in range(3)},QCD_yield=y,signal_m1000=int(p.nsig[5])))
    write('all_working_points.csv',al); print(collections.Counter((r['strategy'],r['architecture'],r['grid'],r['status'].split(':')[0],r['value_source']) for r in al))
    cf=[]
    PR=dict(A=('earlier grid; signal and per-category QCD N_eff >= 25',lambda k:k in OLD and ok(k,25,25)),B=('earlier grid; signal N_eff >= 25',lambda k:k in OLD and ok(k,25)),C=('expanded grid; signal N_eff >= 25',lambda k:ok(k,25)))
    for n,(t,f) in PR.items():
        J={}
        for a,s in STRAT:
            E=[k for k in strategy(s!='assignment_only',a) if f(k)]; k=min([k for k in E if pt(k).Jc],key=lambda k:pt(k).Jc); assert min(pt(x).Ja for x in E)>=.995*pt(k).Jc or min(E,key=lambda x:pt(x).Ja)==k,(n,a,s); J[a,s]=pt(k).Jc; p=pt(k)
            cf.append(dict(configuration=n,description=t,strategy=s,**cut(k),eligible=len(E),J_combine_pb=p.Jc,improvement_over_cms=CMSP.J/p.Jc,original_over_pairwise=None,classification_over_assignment=J[a,'assignment_only']/p.Jc if s!='assignment_only' else None,min_signal_Neff=p.minsig,min_QCD_Neff=p.minneff,min_QCD_Neff_alpha=AL[int(np.argmin(p.neff))]))
        for r in cf[-4:]: r['original_over_pairwise']=J[O,r['strategy']]/J[PW,r['strategy']]
    write('prescription_comparison.csv',cf)
    for r in cf: print(r['configuration'],r['strategy'],r['architecture'],r['dR_max'],r['DP_min'],r['PS_min'],round(r['J_combine_pb'],5),'O/P %.3f'%r['original_over_pairwise'],r['classification_over_assignment'] and round(r['classification_over_assignment'],2),r['min_signal_Neff'],round(r['min_QCD_Neff'],1))
    st=[];sm=[]
    for (lab,k),(a,s) in zip(five()[1:],STRAT):
        E=sorted([x for x in strategy(s!='assignment_only',a) if ok(x,25)],key=lambda x:pt(x).J); b=pt(k).J
        for x in E:
            p=pt(x)
            if p.J<=1.1*b: st.append(dict(method=lab,**cut(x),J_pb=p.J,source='Combine' if p.Jc else 'approximate',J_over_best=p.J/b,min_signal_Neff=p.minsig,**{f'QCD_Neff_{AL[c]}':p.neff[c] for c in range(3)},QCD_yield=sum(q.sum() for q in p.b),signal_eff_m500_raw=int(p.nsig[0]),signal_m1000_raw=int(p.nsig[5]),reliability_note=concern(p)))
        for t in(1.01,1.02,1.05,1.1):
            x=[r for r in st if r['method']==lab and r['J_over_best']<=t]; f=lambda i:' '.join(dict.fromkeys(str(r[i]) for r in x)); sm.append(dict(method=lab,within=f'{100*(t-1):.0f}%',configurations=len(x),dR_values=f('dR_max'),DP_values=f('DP_min'),PS_values=f('PS_min'),QCD_yield_min=min(r['QCD_yield'] for r in x),QCD_yield_max=max(r['QCD_yield'] for r in x),signal_m1000_min=min(r['signal_m1000_raw'] for r in x),signal_m1000_max=max(r['signal_m1000_raw'] for r in x),max_of_min_QCD_Neff=max(min(r[f'QCD_Neff_{AL[c]}'] for c in range(3)) for r in x)))
    write('near_optimum_configurations.csv',st); write('stability_summary.csv',sm)
    for r in sm: print(r)
    sc=[]
    for (lab,k),(a,s) in zip(five()[1:],STRAT):
        for i,ax in enumerate(('dR_max','DP_min','PS_min')):
            if i==2 and not k[1][2]: continue
            for x in sorted([x for x in strategy(1,a) if all(x[1][j]==k[1][j] for j in range(3) if j!=i) and bool(x[1][2])==bool(k[1][2])],key=lambda x:x[1][i]):
                p=pt(x); n=sum(q.sum(1) for q in p.q); sc.append(dict(method=lab,axis=ax,value='none' if math.isinf(x[1][i]) else x[1][i],selected=int(x==k),J_pb=p.J if np.isfinite(p.J) else None,source='Combine' if p.Jc else 'approximate' if np.isfinite(p.J) else 'none',status=status(x),min_signal_Neff=p.minsig,**{f'QCD_Neff_{AL[c]}':p.neff[c] for c in range(3)},QCD_yield=float((WQ@n)),empty_slices=' '.join(SL[t] for t in range(1,20) if n[t]==0),heaviest_populated_slice=next((SL[t] for t in range(20) if n[t]),''),heaviest_slice_raw=int(next((n[t] for t in range(20) if n[t]),0))))
    write('one_dimensional_scans.csv',sc)
