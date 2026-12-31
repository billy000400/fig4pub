"""Phase 3.6: correct and incorrect pairings of the four selected working points, before and after the classifier, and their share of the sensitivity."""
from shared import *; from concurrent.futures import ProcessPoolExecutor; import multiprocessing as mp
_z=np.load(OUT.parent/'octet_optimization_diagnostics'/'data'/'signal_events_preselected.npz'); EV={a:{k.split('|')[1]:_z[k] for k in _z.files if k.startswith(a)} for a in ARCH}
N0=dict(zip(M,(49945,49970,49981,49988,49992,49993,49995,49996,49997,49998,49998)))
def mask(e,p): return e['valid']&(e['dr']<p[0])&(e['d']>p[1])&((e['p'].astype(float)>p[2]) if p[2] else True)
def job(t):
    lab,k,j=t; a,p=k; m=M[j]; e=EV[a]; P=pt(k); at=e['j']==j; r=dict(method=lab,**cut(k),mass_GeV=m,generated=N0[m])
    for st,q in ((('no_PS_cut',p[:2]+(0.,)),('selected',p)) if p[2] else (('selected',p),)):
        s=mask(e,q)&at; al=s&(e['al']>.15)&(e['al']<.5); f=s&(e['cat']>=0); c=e['cor']; n=max(int(f.sum()),1); r.update({f'{st}_in_fit':int(f.sum()),f'{st}_efficiency':f.sum()/N0[m],f'{st}_purity':(f&c).sum()/n,f'{st}_correct_given_reconstructible':(f&c).sum()/max((f&e['tb']).sum(),1),f'{st}_lost_below_threshold':int((al&(e['cat']<0)).sum()),f'{st}_correct_lost_below_threshold':int((al&c&(e['cat']<0)).sum()),f'{st}_correct_in_alpha_range':int((al&c).sum()),f'{st}_within_15pct':(f&(abs(e['m']/m-1)<.15)).sum()/n,f'{st}_median_m2j_over_M':float(np.median(e['m'][f]/m)) if f.any() else None,
          f'{st}_median_m2j_over_M_correct':float(np.median(e['m'][f&c]/m)) if (f&c).any() else None,f'{st}_median_m2j_over_M_wrong':float(np.median(e['m'][f&~c]/m)) if (f&~c).any() else None})
    s=mask(e,p)&at&(e['cat']>=0); sel=dict(all=s,correct=s&e['cor'],wrong=s&~e['cor'],peak=s&(abs(e['m']/m-1)<.15),off_peak=s&(abs(e['m']/m-1)>=.15)); assert s.sum()>=P.nsig[j]
    if p[2]:
        b=mask(e,p[:2]+(0.,))&at&(e['cat']>=0)
        for n,c in(('correct',e['cor']),('wrong',~e['cor'])): r[f'classifier_efficiency_{n}']=(b&c&s).sum()/max((b&c).sum(),1)
    T={}
    for n,q in sel.items(): T[n]=[np.array([np.histogram(e['m'][q&(e['cat']==c)],FE[c])[0][x:y].sum() for x,y in P.g[c]],float) for c in range(3)]
    on=[c for c in range(3) if T['all'][c].sum()>0]; f=lambda h:np.concatenate([h[c] for c in on]); B,V=f(P.b),f(P.v); L={n:float(limit(f(T[n])*WS[m],B,V,f(T[n])*WS[m]**2)[0]*XS[m]) for n in T}; I={n:float(((f(T[n])*WS[m])**2/(B+V)).sum()) for n in T}
    for n in T: r[f'signal_{n}']=int(f(T[n]).sum()); r[f'limit_{n}_pb']=L[n] if math.isfinite(L[n]) else None
    r['limit_ratio_correct_only']=L['correct']/L['all'] if math.isfinite(L['correct']) else None; r['limit_ratio_wrong_only']=L['wrong']/L['all'] if math.isfinite(L['wrong']) else None; r['limit_ratio_peak_only']=L['peak']/L['all'] if math.isfinite(L['peak']) else None
    h=np.histogram(e['m'][s]/m,HE)[0],np.histogram(e['m'][s&e['cor']]/m,HE)[0]; return r,h
HE=np.linspace(0,4,81)
if __name__=='__main__':
    mp.set_start_method('fork'); T=[(lab,k,j) for lab,k in five()[1:] for j in range(11)]
    with ProcessPoolExecutor(8) as ex: R=list(ex.map(job,T))
    write('low_mass_pairing.csv',[r for r,_ in R]); write('mass_shape_correct_wrong.csv',[dict(method=r['method'],mass_GeV=r['mass_GeV'],m2j_over_M_lo=HE[i],m2j_over_M_hi=HE[i+1],correct=int(h[1][i]),wrong=int(h[0][i]-h[1][i])) for r,h in R for i in range(80)])
    for r,_ in R:
        if r['mass_GeV'] in(500,600,700,1000,1500): print(r['method'],r['mass_GeV'],'n',r['signal_all'],'eff %.4f pur %.3f in15 %.2f'%(r['selected_efficiency'],r['selected_purity'],r['selected_within_15pct']),'pre-PS pur',round(r.get('no_PS_cut_purity') or 0,3),'eff cor/wr',round(r.get('classifier_efficiency_correct') or 0,4),round(r.get('classifier_efficiency_wrong') or 0,4),'lim ratio cor %s wrong %s'%(r['limit_ratio_correct_only'] and round(r['limit_ratio_correct_only'],2),r['limit_ratio_wrong_only'] and round(r['limit_ratio_wrong_only'],2)))
