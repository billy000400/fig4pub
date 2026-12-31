"""Write shape files and datacards in the format of the official builder, from arrays. Used for every diagnostic variant."""
from shared import *; import uproot
CH=('alpha_0p15_0p25','alpha_0p25_0p35','alpha_0p35_0p50')
def th1(name,v,w,e):
    I=uproot.writing.identify; v,w,e=[np.asarray(x,float) for x in(v,w,e)]
    return I.to_TH1x(fName=name,fTitle='',data=np.concatenate([[0],v,[0]]),fEntries=float(v.sum()),fTsumw=float(v.sum()),fTsumw2=float(w.sum()),fTsumwx=0.,fTsumwx2=0.,fSumw2=np.concatenate([[0],w,[0]]),fXaxis=I.to_TAxis(fName='xaxis',fTitle='',fNbins=len(v),fXmin=float(e[0]),fXmax=float(e[-1]),fXbins=e))
def card(m,on):
    L='-'*100; n=len(on); t=[f'imax {n}  number of channels','jmax 1  number of backgrounds','kmax *  number of nuisance parameters',L]
    for c in on: t+=[f'shapes sig {CH[c]} shapes_spanet.root {CH[c]}/sig_m{m}',f'shapes qcd {CH[c]} shapes_spanet.root {CH[c]}/qcd',f'shapes data_obs {CH[c]} shapes_spanet.root {CH[c]}/data_obs']
    t+=[L,'bin '+' '.join(CH[c] for c in on),'observation '+' '.join(['-1']*n),L,'bin '+' '.join(f'{CH[c]} {CH[c]}' for c in on),'process '+' '.join(['sig qcd']*n),'process '+' '.join(['0 1']*n),'rate '+' '.join(['-1 -1']*n),L,
        'lumi_13p6TeV lnN '+' '.join(['1.016 1.016']*n),'qcd_norm lnN '+' '.join(['- 1.20']*n),L,'* autoMCStats 10 0 1']
    return '\n'.join(t)+'\n'
def write_set(root,name_,E,B,V,S,keep=(0,1,2),trim=True,sig_err=1.,qcd_rel=None,data=None):
    """E edges, B,V QCD yield and sumw2, S raw signal [mass,bin] per category. data: Asimov contents if different from B. Returns masses that have a card."""
    d=Path(root)/name_/'spanet'; d.mkdir(parents=True,exist_ok=True); done=[]
    with uproot.recreate(d/'shapes_spanet.root') as f:
        for c in keep:
            if not len(B[c]): continue
            v=V[c] if qcd_rel is None else (qcd_rel*np.asarray(B[c]))**2; f[f'{CH[c]}/qcd']=th1('qcd',B[c],v,E[c]); x=B[c] if data is None else data[c]; f[f'{CH[c]}/data_obs']=th1('data_obs',x,x,E[c])
            for j,m in enumerate(M): f[f'{CH[c]}/sig_m{m}']=th1(f'sig_m{m}',S[c][j]*WS[m],S[c][j]*WS[m]**2*sig_err,E[c])
    for j,m in enumerate(M):
        live=[c for c in keep if len(B[c]) and S[c][j].sum()>0]; on=live if trim else [c for c in keep if len(B[c])]
        if live: (d/f'datacard_spanet_m{m}.txt').write_text(card(m,on)); done.append(m)
    return done
def edges_of(P): return [np.array([FE[c][a] for a,_ in P.g[c]]+[FE[c][P.g[c][-1][1]]],float) for c in range(3)]
def write_nominal(root,k,name_=None,**z): P=get(k); return write_set(root,name_ or label(k),edges_of(P),P.b,P.v,P.sr,**z)
