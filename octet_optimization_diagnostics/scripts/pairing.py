"""Section 5: what the classifier selects - correct and wrong pairings, mass shape, kinematics, contribution to the limit."""
from common import *; from likelihood import limit
Z=np.load(DATA/'signal_events_preselected.npz'); EV={a:{k.split('|')[1]:Z[k] for k in Z.files if k.startswith(a)} for a in ARCH}
def cutmask(e,p): return e['valid']&(e['dr']<p[0])&(e['d']>p[1])&((e['p'].astype(float)>p[2]) if p[2] else True)
N0={m:n for m,n in zip(M,(49945,49970,49981,49988,49992,49993,49995,49996,49997,49998,49998))}
if __name__=='__main__':
    rows=[]; mk=[]; sc=[]
    for a in ARCH:
        e=EV[a]; W=[('preselected',(INF,-1.,0.)),('common dR/DP, no classifier',(3.,.3,0.)),('signal+QCD point without classifier',JOINT[1,a][:2]+(0.,)),('signal+QCD point',JOINT[1,a]),('signal-only point without classifier',SIGONLY[1,a][:2]+(0.,)),('signal-only point',SIGONLY[1,a]),('assignment-only signal+QCD point',JOINT[0,a])]
        for n,p in W:
            q=cutmask(e,p); 
            for j,m in enumerate(M):
                s=q&(e['j']==j); al=(e['al']>.15)&(e['al']<.5); f=s&(e['cat']>=0); cr=e['cor']; tb=e['tb']
                d=dict(stage=n,working_point=name(p) if n!='preselected' else '',architecture=a,mass_GeV=m,generated=N0[m],selected=int(s.sum()),selected_in_alpha_range=int((s&al).sum()),selected_in_fit_range=int(f.sum()),efficiency_fit_range=f.sum()/N0[m],correct_selected=int((s&cr).sum()),purity_selected=(s&cr).sum()/max(s.sum(),1),correct_in_fit_range=int((f&cr).sum()),purity_in_fit_range=(f&cr).sum()/max(f.sum(),1),reconstructible_in_fit_range=int((f&tb).sum()),correct_given_reconstructible=(f&cr).sum()/max((f&tb).sum(),1),
                    fraction_above_mass=(f&(e['m']>m)).sum()/max(f.sum(),1),fraction_above_1p15_mass=(f&(e['m']>1.15*m)).sum()/max(f.sum(),1),fraction_within_15pct=(f&(abs(e['m']/m-1)<.15)).sum()/max(f.sum(),1),median_m2j_over_mass=float(np.median(e['m'][f]/m)) if f.sum() else None,median_m4j_GeV=float(np.median(e['m4'][f])) if f.sum() else None,
                    correct_lost_below_threshold=int((s&al&cr&(e['cat']<0)).sum()),correct_in_alpha_range=int((s&al&cr).sum()),wrong_lost_below_threshold=int((s&al&~cr&(e['cat']<0)).sum()),**{f'fit_{AL[c]}':int((s&(e['cat']==c)).sum()) for c in range(3)},**{f'fit_correct_{AL[c]}':int((s&(e['cat']==c)&cr).sum()) for c in range(3)})
                rows.append(d)
        for n in('preselected','common dR/DP, no classifier','signal+QCD point without classifier','signal+QCD point','signal-only point'):
            print(a[:4],n); [print('   ',r['mass_GeV'],'fit',r['selected_in_fit_range'],'pur %.3f'%r['purity_in_fit_range'],'cor|reco %.3f'%r['correct_given_reconstructible'],'reco',r['reconstructible_in_fit_range'],'>1.15M %.2f'%r['fraction_above_1p15_mass'],'in15%% %.2f'%r['fraction_within_15pct'],'med m/M',r['median_m2j_over_mass'] and round(r['median_m2j_over_mass'],2),'m4j',r['median_m4j_GeV'] and round(r['median_m4j_GeV']),'correct lost thr %d/%d'%(r['correct_lost_below_threshold'],r['correct_in_alpha_range'])) for r in rows if r['architecture']==a and r['stage']==n and r['mass_GeV'] in(500,600,700,800,1000,1500)]
    write('signal_pairing_by_mass.csv',rows)
    # classifier efficiency for correct / wrong at fixed m2j windows: is it the pairing or the kinematics?
    kk=[]
    for a in ARCH:
        e=EV[a]; p=JOINT[1,a]; base=cutmask(e,p[:2]+(0.,)); s=cutmask(e,p)
        for j,m in enumerate(M):
            for lo,hi in((0,1000),(1000,1500),(1500,2000),(2000,2500),(2500,3500),(3500,1e9)):
                for c,l in((True,'correct'),(False,'wrong')):
                    x=base&(e['j']==j)&(e['m4']>=lo)&(e['m4']<hi)&(e['cor']==c); kk.append(dict(architecture=a,mass_GeV=m,m4j_lo=lo,m4j_hi=hi,pairing=l,before=int(x.sum()),after=int((x&s).sum()),classifier_efficiency=(x&s).sum()/max(x.sum(),1)))
    write('classifier_efficiency_by_m4j_and_pairing.csv',kk)
    for a in ARCH:
        for m in(500,700,1000): print(a[:4],m,[(r['m4j_lo'],r['pairing'][0],r['before'],round(r['classifier_efficiency'],4)) for r in kk if r['architecture']==a and r['mass_GeV']==m])
