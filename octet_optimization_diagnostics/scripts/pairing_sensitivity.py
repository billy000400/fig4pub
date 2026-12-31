"""Section 5: share of the expected limit carried by correct pairs / by the mass peak; classifier efficiency against alpha."""
from pairing import *; import multiprocessing as mp; from concurrent.futures import ProcessPoolExecutor
def job(t):
    b,a,p,crit,m=t; e=EV[a]; j=M.index(m); P=pt((a,p)); s=cutmask(e,p)&(e['j']==j)&(e['cat']>=0); r=dict(cut((a,p)),criterion=crit,mass_GeV=m)
    sel={'all':s,'correct pairs only':s&e['cor'],'wrong pairs only':s&~e['cor'],'peak only (|m2j/M-1|<0.15)':s&(abs(e['m']/m-1)<.15),'off-peak only':s&(abs(e['m']/m-1)>=.15),'above peak (m2j>1.15M)':s&(e['m']>1.15*m)}
    S={}
    for n,q in sel.items():
        h=[]
        for c in range(3):
            fine=np.histogram(e['m'][q&(e['cat']==c)],FE[c])[0]; h.append(np.array([fine[x:y].sum() for x,y in P.g[c]],float))
        S[n]=h
    on=[c for c in range(3) if S['all'][c].sum()>0]; f=lambda h:np.concatenate([h[c] for c in on]); B,V=f(P.b),f(P.v); T=np.stack([f(S[n]) for n in sel]); w=WS[m]
    ok_=T.sum(1)>0; L=np.full(len(T),INF); L[ok_]=limit(T[ok_]*w,np.tile(B,(ok_.sum(),1)),np.tile(V,(ok_.sum(),1)),T[ok_]*w*w)*XS[m]
    inf={n:float((T[i]**2/(B+V)).sum()) for i,n in enumerate(sel)}
    for i,n in enumerate(sel): r['events: '+n]=int(T[i].sum()); r['limit_pb: '+n]=float(L[i]) if np.isfinite(L[i]) else None; r['limit_ratio_to_all: '+n]=float(L[i]/L[0]) if np.isfinite(L[i]) else None
    d=(T[0]*w)**2/(B+V); o=np.argsort(-d)[:3]; r['top3_bins_info_share']=float(d[o].sum()/d.sum()); r['qcd_yield_in_top_bin']=float(B[o[0]]); r['qcd_raw_in_top_bin']=int(f(P.n)[o[0]]); r['signal_raw_in_top_bin']=int(T[0][o[0]])
    return r
if __name__=='__main__':
    mp.set_start_method('fork'); T=[(b,a,p,c,m) for c,R in(('signal-only',SIGONLY),('signal+QCD',JOINT)) for (b,a),p in R.items() for m in M]
    with ProcessPoolExecutor(8) as ex: R=list(ex.map(job,T))
    write('sensitivity_by_pairing_and_peak.csv',R)
    for r in R:
        if r['mass_GeV'] in(500,600,700,800,1000,1500): print(r['architecture'][:4],r['dR_max'],r['DP_min'],r['PS_min'],r['criterion'],r['mass_GeV'],{n[:9]:(r['events: '+n],r['limit_ratio_to_all: '+n] and round(r['limit_ratio_to_all: '+n],2)) for n in('correct pairs only','wrong pairs only','peak only (|m2j/M-1|<0.15)','off-peak only')},'top bin S',r['signal_raw_in_top_bin'],'B',round(r['qcd_yield_in_top_bin'],1),'rawB',r['qcd_raw_in_top_bin'])
    rows=[]
    for a in ARCH:
        e=EV[a]; p=JOINT[1,a]; base=cutmask(e,p[:2]+(0.,)); s=cutmask(e,p)
        for j,m in enumerate(M):
            for lo in np.arange(.15,.5,.05):
                for c in(True,False):
                    x=base&(e['j']==j)&(e['al']>=lo)&(e['al']<lo+.05)&(e['cor']==c); rows.append(dict(architecture=a,mass_GeV=m,alpha_lo=round(lo,2),alpha_hi=round(lo+.05,2),pairing='correct' if c else 'wrong',before=int(x.sum()),after=int((x&s).sum()),classifier_efficiency=(x&s).sum()/max(x.sum(),1)))
    write('classifier_efficiency_by_alpha_and_pairing.csv',rows)
    for a in ARCH:
        for m in(500,700,1000): print(a[:4],m,[(r['alpha_lo'],r['pairing'][0],r['before'],round(r['classifier_efficiency'],4)) for r in rows if r['architecture']==a and r['mass_GeV']==m])
    # QCD against alpha, for the same selections
    H=np.load(DATA/'score_histograms.npz'); LG=np.linspace(-16,18,1701)
    for a in ARCH:
        x=JOINT[1,a][2]; i=np.searchsorted(LG,math.log(x/(1-x))); print(a,'QCD classifier efficiency by alpha category (own point):',[ '%.2e'%((WQ@H[f'{a}|qcd|own_a{c}|logit'][:,i:].sum(1))/(WQ@H[f'{a}|qcd|own_a{c}|logit'].sum(1))) for c in range(3)],'signal 1000:',['%.3f'%(H[f'{a}|sig|own_a{c}|logit'][5,i:].sum()/H[f'{a}|sig|own_a{c}|logit'][5].sum()) for c in range(3)],'signal 500:',['%.3f'%(H[f'{a}|sig|own_a{c}|logit'][0,i:].sum()/H[f'{a}|sig|own_a{c}|logit'][0].sum()) for c in range(3)])
