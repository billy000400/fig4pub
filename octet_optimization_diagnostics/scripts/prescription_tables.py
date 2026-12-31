"""Tables for the comparison of prescriptions and the leave-one-category-out study."""
from common import *; import pickle
R,meta=pickle.load(open(HERE/'_presc.pkl','rb')); TH=(5,10,12,15,20,25,30,45)
FL={}
for r in csv.DictReader(open(OUT/'qcd_extrapolation_all_points.csv')):
    f=lambda x,n:n if x in('none','') else float(x); k=(r['architecture'],(f(r['dR_max'],INF),f(r['DP_min'],0.),f(r['PS_min'],0.))); FL[k]=f(r['J_carried slope_no_MC_stat_pb'],None)
V=collections.defaultdict(dict)
for r in csv.DictReader(open(DATA/'combine_limits_variants.csv')): V[(r['architecture'],(float(r['dR_max']),float(r['DP_min']),float(r['PS_min']))),r['variant'],r['mode']][int(r['mass_GeV'])]=float(r['median_limit_pb'])
def var(k,v,mode='nominal'):
    d=V.get((k,v,mode)); return np.array([d.get(m,INF) for m in M]) if d else None
glob=lambda P:float(sum(b.sum() for b in P.b)**2/sum(v.sum() for v in P.v))
def impact(k): f=combine(k,'frozen'); n=combine(k); return gm(n/f) if f is not None else None
rows=[]
def add(pres,par,br,cand):
    """cand: arch -> list of (J,key,info)"""
    J={}
    for a in ARCH:
        E=sorted(cand[a],key=lambda x:(x[0],-x[1][1][0],x[1][1][1])); d=dict(prescription=pres,parameter=par,branch='classification' if br else 'assignment_only',architecture=a,eligible=len(E))
        if E:
            j,k,info=E[0]; P=pt(k); J[a]=j; d.update(working_point=name(k[1]),J_pb=j,categories_kept=info,**{f'QCD_Neff_{AL[c]}':P.neff[c] for c in range(3)},QCD_Neff_global=glob(P) if P.valid else None,min_signal_Neff=int(min(sum(P.s[c][i].sum() for c in range(3)) for i in range(11))),J_nominal_over_frozen=impact(k) if P.valid else None,J_all_categories_filled_no_MC_stat_pb=FL.get(k))
        rows.append(d)
    r=J[O]/J[PW] if len(J)==2 else None
    for d in rows[-2:]: d['ratio_original_over_pairwise']=r
    x,y=rows[-2:]; print(f"{pres:4s} {par!s:14s} {'cls' if br else 'asg'} | {x['eligible']:3d} {x.get('working_point','-'):18s} {x.get('J_pb',0):.5f} [{x.get('categories_kept')}] | {y['eligible']:3d} {y.get('working_point','-'):18s} {y.get('J_pb',0):.5f} [{y.get('categories_kept')}] | ratio {r and round(r,3)} | filled {x.get('J_all_categories_filled_no_MC_stat_pb') or 0:.4f} {y.get('J_all_categories_filled_no_MC_stat_pb') or 0:.4f}")
for br in(0,1):
    full=lambda k:(pt(k).J,k,'all')
    base={a:[k for k in pts(br,a) if ok(k,25) and np.isfinite(pt(k).J)] for a in ARCH}
    add('none','signal>=25',br,{a:[full(k) for k in base[a]] for a in ARCH})
    for t in TH: add('A',t,br,{a:[full(k) for k in base[a] if pt(k).minneff>=t*(1-1e-9)] for a in ARCH})
    for t in(0,)+TH:
        c={a:[] for a in ARCH}
        for a in ARCH:
            for k in pts(br,a):
                P=pt(k); sub=tuple(i for i in range(3) if P.neff[i]>=max(t,1e-9))
                if sub==(0,1,2):
                    if ok(k,25) and np.isfinite(P.J): c[a].append(full(k))
                elif (k,'B',sub) in R and np.isfinite(R[k,'B',sub]).all(): c[a].append((gm(R[k,'B',sub]),k,'+'.join(AL[i] for i in sub)))
        add('B',t,br,c)
    for bn,l in((4,'50% per bin'),(11.111,'30% per bin'),(25,'20% per bin')): add('C',l,br,{a:[(gm(R[k,'C',bn]),k,'all with a supported bin') for k in pts(br,a) if (k,'C',bn) in R and np.isfinite(R[k,'C',bn]).all()] for a in ARCH})
    for t in(1.5,1.75,2.,2.5): add('D',f'nom/frozen<{t}',br,{a:[full(k) for k in base[a] if impact(k) and impact(k)<t] for a in ARCH})
    for t in TH+(100,): add('E',t,br,{a:[full(k) for k in base[a] if glob(pt(k))>=t] for a in ARCH})
write('prescription_comparison.csv',rows)
print('\n--- leave one category out (Combine)'); L=[]
for k in sorted({k for k,v,mo in V if v.startswith('without')},key=str):
    f=combine(k); ff=combine(k,'frozen'); P=pt(k); o=[]
    for c in range(3):
        n=var(k,'without_alpha_'+AL[c])
        if n is None: continue
        fr=var(k,'without_alpha_'+AL[c],'frozen')
        for i,m in enumerate(M): L.append(dict(cut(k),removed_alpha=AL[c],kept=' + '.join(AL[x] for x in range(3) if x!=c),mass_GeV=m,limit_full_pb=f[i],limit_without_pb=n[i] if np.isfinite(n[i]) else None,I_c=n[i]/f[i]-1 if np.isfinite(n[i]) else None,limit_full_frozen_pb=ff[i],limit_without_frozen_pb=fr[i] if fr is not None and np.isfinite(fr[i]) else None,QCD_Neff_removed=P.neff[c],signal_raw_removed=int(P.sr[c][i].sum())))
        z=np.isfinite(n); s=gm(n) if z.all() else None; o.append((AL[c][:4],'Neff %.1f'%P.neff[c],'J %s'%(s and round(s,5)),'I(J) %.3f'%(gm(n[z]/f[z])-1),'max %.2f'%(n[z]/f[z]-1).max(), 'nolimit' if not z.all() else ''))
    print(k[0][:4],name(k[1]),'J %.5f'%gm(f),o)
write('leave_one_category_out.csv',L)
print('\n--- MC statistics decomposition (Combine)'); D=[]
for k in sorted({k for k,v,mo in V if v=='QCD_MC_stat_off'},key=str):
    n,f,sg,bk=combine(k),combine(k,'frozen'),var(k,'signal_MC_stat_off'),var(k,'QCD_MC_stat_negligible')
    D.append(dict(cut(k),J_nominal=gm(n),J_signal_MC_stat_off=gm(sg),J_QCD_MC_stat_negligible=gm(bk),J_all_MC_stat_frozen=gm(f),nominal_over_frozen=gm(n/f),nominal_over_signal_off=gm(n/sg),nominal_over_QCD_negligible=gm(n/bk),largest_mass_ratio=float((n/f).max()),mass_of_largest=M[int((n/f).argmax())])); print(k[0][:4],name(k[1]),{a:round(b,4) for a,b in D[-1].items() if isinstance(b,float) and a not in('dR_max','DP_min','PS_min')})
write('mc_statistics_decomposition.csv',D)
na=[(k,mo,m,x,combine(k,'frozen')[M.index(m)]) for (k,v,mo),d in V.items() if v.startswith('autoMC') for m,x in d.items()]; print('autoMCStats removed vs frozen',na)
# approximate likelihood against Combine for category removal
e=[(R[k,'B',s][i]/var(k,'without_alpha_'+AL[c])[i]-1) for (k,t,s) in R if t=='B' and len(s)==2 for c in range(3) if c not in s and var(k,'without_alpha_'+AL[c]) is not None for i in range(11)]; print('approx/Combine for removed category: n',len(e),'max dev',max(map(abs,e)) if e else None)
