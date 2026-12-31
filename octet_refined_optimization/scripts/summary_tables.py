"""Signal statistics, limits and ratios of the five methods at every mass."""
from shared import *; import robustness_tables as R; from pairing_wp import N0
F=five(); LB=[l for l,_ in F]; rows=[]; rt=[]
for l,k in F:
    P=get(k)
    for j,m in enumerate(M): n=int(P.nsig[j]); rows.append(dict(method=l,mass_GeV=m,limit_pb=R.L(l,'nominal')[j],signal_raw_in_fit=n,signal_Neff=n,signal_efficiency_of_generated=n/N0[m],signal_yield_355fb=n*WS[m],generated_events=N0[m],**{f'signal_raw_{AL[c]}':int(P.sr[c][j].sum()) for c in range(3)}))
write('signal_statistics_and_limits.csv',rows)
Q=[('cms_over_original_assignment',0,1),('cms_over_pairwise_assignment',0,2),('cms_over_original_classification',0,3),('cms_over_pairwise_classification',0,4),('original_over_pairwise_assignment',1,2),('original_over_pairwise_classification',3,4),('classification_gain_original',1,3),('classification_gain_pairwise',2,4)]
for t,v,mc in(('nominal','nominal','profiled'),('all MC statistics frozen','nominal','frozen'),('bins with QCD N_eff >= 4','bins_qcd_neff4','profiled'),('missing slices extrapolated','fillsim_carried_slope','profiled'),('missing slices extrapolated, frozen','fill_carried_slope','frozen')):
    x=[R.L(l,v,mc) for l in LB]
    for n,a,b in Q: r=x[a]/x[b]; rt.append(dict(scenario=t,ratio=n,geomean_500_1500=gm(r),geomean_700_1500=gm(r[2:]),**{f'm{m}':y for m,y in zip(M,r)}))
write('limit_ratios_by_mass.csv',rt)
