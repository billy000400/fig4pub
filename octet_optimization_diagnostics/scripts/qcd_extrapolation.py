"""Diagnostic only: QCD templates with the finite-simulation holes filled by factorisation.
For one (dR, DP), slice s and alpha category c:   N(s, bin | P>x) -> N(s, bin | P>0.98) * R(s | x),
R = retention N(P>x)/N(P>0.98), fitted per category as a binomial, logit R = a + slope terms in ln(pThat). Three variants of the slope are run.
Shape inside a slice is taken from P>0.98. Checked against the directly simulated templates where those are populated."""
from common import *; from likelihood import limit; from scipy.optimize import minimize, minimize_scalar; from concurrent.futures import ProcessPoolExecutor; import multiprocessing as mp
MID=np.array([60,150,250,350,450,550,650,750,850,950,1050,1150,1250,1350,1450,1550,1650,1750,1850,2050.]); T=np.log(MID/600); REF=.98
def fit(n,N,slope=None):
    """binomial fit of the retention; slope=None: free slope in ln pThat; 0: constant; array: fixed slope terms"""
    u=N>0
    if n.sum()==0: return np.zeros(len(n)),np.zeros(1)
    X=np.stack([T,T*T],1); r=n.sum()/N.sum(); i0=math.log(r/(1-r)) if r<1 else 9.; nll=lambda e:float((N[u]*np.logaddexp(0,e[u])-n[u]*e[u]).sum())
    if slope is None:
        k=2 if n.sum()>200 else 1; p=minimize(lambda p:nll(p[0]+X[:,:k]@p[1:])+.05*float((p[1:]**2).sum()),np.r_[i0,np.zeros(k)],method='BFGS').x; e=p[0]+X[:,:k]@p[1:]; sl=p[1:]
    else:
        sl=np.atleast_1d(slope); h=X[:,:len(sl)]@sl; p=minimize_scalar(lambda c:nll(c+h),bounds=(i0-8,i0+8),method='bounded').x; e=p+h
    return 1/(1+np.exp(-np.clip(e,-40,40))),sl
AXPS=[.98,.99,.995,.998,.999,.9995,.9998,.9999,.99995,.99998]
def filled(k,variant='carried slope'):
    """carried slope (default): the pThat dependence of R is taken from the tightest threshold with >200 surviving raw events, only the level is fitted"""
    a,(d,dp,x)=k; ref=(a,(d,dp,REF))
    if ref not in IX or x<REF: return None
    q,Q=QC[IX[k]].astype(float),QC[IX[ref]].astype(float); o=np.zeros_like(q)
    for c in range(3):
        n,N=q[:,c].sum(1),Q[:,c].sum(1); sl=None
        if variant=='constant': sl=0.
        elif variant=='carried slope' and n.sum()<=200:
            for y in reversed([y for y in AXPS if y<x]):
                j=(a,(d,dp,y))
                if j in IX and QC[IX[j]][:,c].sum()>200: sl=fit(QC[IX[j]][:,c].sum(1).astype(float),N)[1] if y>REF else 0.; break
        o[:,c]=Q[:,c]*fit(n,N,sl)[0][:,None]
    return o
VAR=('carried slope','free slope','constant')
def pack(P,nb=45):
    B=np.zeros((3,nb));V=np.zeros((3,nb));S=np.zeros((11,3,nb))
    for c in range(3):
        k=len(P.b[c]); B[c,:k]=P.b[c]; V[c,:k]=P.v[c]; S[:,c,:k]=P.sr[c]
    return B,V,S
def batch(L_):
    """no-MC-statistics J for a list of packed templates"""
    out=np.zeros((len(L_),11))
    for j,m in enumerate(M):
        s=np.stack([x[2][j] for x in L_]); on=(s.sum(-1)>0)[...,None]; b=np.stack([x[0] for x in L_])*on; r=lambda x:x.reshape(len(L_),-1)
        out[:,j]=limit(r(s)*WS[m],r(b),0*r(b),0*r(s),frozen=True)*XS[m]
    return np.exp(np.log(out).mean(1))
def job(K):
    R=[];T_=[];W=[]
    for k in K:
        P=pt(k); mf=int(min(sum(P.s[c][j].sum() for c in range(3)) for j in range(11)))
        d=dict(cut(k),direct_template_valid=P.valid,min_signal_events=mf,min_QCD_Neff_direct=P.minneff if P.valid else 0.,J_nominal_pb=P.J if np.isfinite(P.J) else None); R.append(d)
        for c in range(3): d[f'yield_direct_{AL[c]}']=float((WQ@P.q[c]).sum())
        if P.valid and P.minsig>0: T_.append(pack(P)); W.append((d,'J_direct_no_MC_stat_pb'))
        for v in VAR:
            f=filled(k,v)
            if f is None: continue
            F=Pt(k,q=f)
            for c in range(3): d[f'yield_{v}_{AL[c]}']=float((WQ@F.q[c]).sum())
            if F.valid and F.minsig>0: T_.append(pack(F)); W.append((d,f'J_{v}_no_MC_stat_pb'))
    for (d,n),x in zip(W,batch(T_)): d[n]=float(x)
    return R
if __name__=='__main__':
    # closure: predicted against simulated final templates
    cl=[]
    for a,p in list({(a,q) for (b,a),q in list(SIGONLY.items())+list(JOINT.items()) if b})+[(O,(3.,.3,.998)),(PW,(3.5,.3,.995)),(PW,(3.5,.3,.999)),(O,(3.,.3,.9995))]:
        P=pt((a,p)); f=filled((a,p))
        for c in range(3):
            g=P.g[c]; n=P.q[c]; F=f[:,c,:NF[c]]; 
            chi=0;nd=0
            for lo in range(0,NF[c],4):
                b,v,e=(WQ@n)[lo:lo+4].sum(),((WQ**2)@n)[lo:lo+4].sum(),(WQ@F)[lo:lo+4].sum(); ve=((WQ**2)@F)[lo:lo+4].sum()
                if e**2/max(ve,1e-30)>4: chi+=(b-e)**2/ve; nd+=1
            cl.append(dict(cut((a,p)),alpha=AL[c],yield_simulated=float((WQ@n).sum()),stat_unc=float(math.sqrt(((WQ**2)@n).sum())),yield_filled=float((WQ@F).sum()),chi2_coarse_bins=chi,coarse_bins=nd)); r=cl[-1]
            print(a[:4],name(p),AL[c],'sim %.4g +- %.2g filled %.4g chi2/n %.1f/%d'%(r['yield_simulated'],r['stat_unc'],r['yield_filled'],chi,nd))
    write('qcd_extrapolation_closure.csv',cl)
    mp.set_start_method('fork'); K=[k for a in ARCH for k in pts(1,a) if k[1][2]>=REF]
    with ProcessPoolExecutor(8) as ex: R=[r for x in ex.map(job,[K[i::32] for i in range(32)]) for r in x]
    R.sort(key=lambda r:(r['architecture'],str(r['dR_max']),str(r['DP_min']),r['PS_min'])); write('qcd_extrapolation_all_points.csv',R)
    for v in VAR:
        n=f'J_{v}_no_MC_stat_pb'
        for lo,hi in((25,50),(50,100),(100,1e9)):
            x=np.array([r[n]/r['J_direct_no_MC_stat_pb'] for r in R if r.get(n) and r.get('J_direct_no_MC_stat_pb') and lo<=r['min_QCD_Neff_direct']<hi]); print(v,'closure in J, direct QCD Neff',lo,hi,len(x),'median %.3f p16 %.3f p84 %.3f'%tuple(np.percentile(x,[50,16,84])))
        for s_ in(25,):
            b={}
            for a in ARCH:
                E=sorted([r for r in R if r['architecture']==a and r.get(n) and r['min_signal_events']>=s_],key=lambda r:r[n]); b[a]=E[0][n]
                print('  ',v,a,len(E),[(r['dR_max'],r['DP_min'],r['PS_min'],round(r[n],5),r['min_signal_events'],round(r['min_QCD_Neff_direct'],1)) for r in E[:4]])
            print('   ratio original/pairwise %.3f'%(b[O]/b[PW]))
