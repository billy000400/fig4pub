"""Phase 3: cards of every robustness variant at the five fixed selections. `variants.py build <dir>` writes sets and the job list, `ingest <raw.csv>` stores the Combine limits."""
from cards import *; from missing import *
def rebin(P,nmin=4.):
    """merge the nominal bins from the left until QCD N_eff reaches nmin; an incomplete remainder joins the last complete bin. Uses background only.
    A category whose total N_eff is below nmin cannot satisfy the requirement: it is kept as a single bin and reported (dropping it is the leave-one-out test)."""
    E=edges_of(P);o=[[],[],[],[]]
    for c in range(3):
        b,v=P.b[c],P.v[c]; g=[];s=0
        for t in range(1,len(b)+1):
            if b[s:t].sum()**2/v[s:t].sum()>=nmin*(1-1e-9): g.append((s,t)); s=t
        if g: g[-1]=(g[-1][0],len(b))
        else: g=[(0,len(b))]
        f=lambda x:np.stack([x[...,i:j].sum(-1) for i,j in g],-1)
        o[0].append(np.array([E[c][i] for i,_ in g]+[E[c][-1]])); o[1].append(f(b)); o[2].append(f(v)); o[3].append(f(P.sr[c]))
    return o
def bound_yield(k,s):
    """95% one-sided binomial bound for one zero-survivor slice (whole selection), split over categories like the looser selection or the nominal background"""
    P=get(k); n=np.stack([x.sum(1) for x in P.q],1); assert n[s].sum()==0
    y=NR[s]*eps95(NR[s])*WQ[s]
    f=None
    if k!='cms' and k[1][2]:
        q=QC[IX[k[0],k[1][:2]+(.98,)]]; f=next((q[t].sum(1).astype(float) for t in range(s,20) if q[t].sum()>0),None)
    if f is None: f=next(n[t] for t in range(s+1,20) if n[t].sum()>0)
    Y=np.zeros((20,3)); Y[s]=y*f/f.sum(); return Y
def variants(k):
    """fill_*, bound95_*: added yield Y enters with sumw2 = w*Y. For Y well below one event per bin Combine then sees an error above 100%, an extreme case.
    fillsim_*, boundsim95_*: same added yield, sumw2 as simulated (no statistical term for the addition)."""
    P=get(k); E=edges_of(P); N=(E,P.b,P.v,P.sr); V={}
    V['nominal']=(N,{},('nominal','frozen')); V['no_signal_mcstat']=(N,dict(sig_err=0.),('nominal',)); V['qcd_mcstat_1e-4']=(N,dict(qcd_rel=1e-4),('nominal',))
    for c in range(3): V[f'without_{CH[c]}']=(N,dict(keep=tuple(x for x in range(3) if x!=c)),('nominal','frozen'))
    if any(P.sr[c][j].sum()==0 for c in range(3) for j in range(11)): V['keep_zero_signal_categories']=(N,dict(trim=False),('nominal','frozen'))
    V['bins_qcd_neff4']=(tuple(rebin(P)),{},('nominal','frozen'))
    for v in VARIANTS:
        B,W=with_addition(k,extrapolated(k,v)); V['fill_'+v.replace(' ','_')]=((E,B,W,P.sr),{},('nominal','frozen')); V['fillsim_'+v.replace(' ','_')]=((E,B,P.v,P.sr),{},('nominal',))
        if k=='cms' or not k[1][2]: break                   # the three variants differ only for a classifier threshold
    n=np.stack([x.sum(1) for x in P.q],1).sum(1)
    for s in range(1,20):
        if n[s]==0 and WQ[s]>1: B,W=with_addition(k,bound_yield(k,s)); V[f'bound95_{SL[s]}']=((E,B,W,P.sr),{},('nominal','frozen')); V[f'boundsim95_{SL[s]}']=((E,B,P.v,P.sr),{},('nominal',))
    return V
if __name__=='__main__' and sys.argv[1]=='build':
    R=Path(sys.argv[2]); only=sys.argv[3:]; J={'nominal':[],'frozen':[]}
    for sh,(lab,k) in zip(SHORT,five()):
        for v,(T,z,mo) in variants(k).items():
            if only and not any(v.startswith(o) for o in only): continue
            done=write_set(R,f'v_{sh}__{v}',*T,**z)
            for m in mo: J[m]+=[f'v_{sh}__{v} {x}' for x in done]
            if len(done)<11: print(sh,v,'no card at',sorted(set(M)-set(done)))
    for m,j in J.items(): (R.parent/f'jobs_v_{m}.txt').write_text('\n'.join(j)+'\n'); print(m,len(j))
if __name__=='__main__' and sys.argv[1]=='build_events':            # the most influential single events of single_event_removal.csv, in Combine
    from influence import removed
    R=Path(sys.argv[2]); J=[]; T=list(csv.DictReader(open(OUT/'single_event_removal.csv')))
    for sh,(lab,k) in zip(SHORT,five()):
        x=[r for r in T if r['method']==lab]; top=sorted(x,key=lambda r:-abs(float(r['J_change'])))[:2]+sorted(x,key=lambda r:-abs(float(r['change_m500'])))[:1]
        for r in {id(r):r for r in top}.values():
            c=AL.index(r['alpha']); f=int(np.argmin(abs(FE[c]-float(r['m_lo'])))); P,B,W,S=removed(k,SL.index(r['pthat_slice_GeV']),c,f); v=f"noevent_{r['pthat_slice_GeV']}_{c}_{f}"; J+=[f'v_{sh}__{v} {m}' for m in write_set(R,f'v_{sh}__{v}',edges_of(P),B,W,S)]
    J=list(dict.fromkeys(J)); (R.parent/'jobs_ev.txt').write_text('\n'.join(J)+'\n'); print(len(J))
if __name__=='__main__' and sys.argv[1]=='ingest':
    F=dict(zip(SHORT,five())); rows=[]
    for r in csv.reader(open(sys.argv[2])):
        if not r[0].startswith('v_'): continue
        sh,v=r[0][2:].split('__'); m=int(r[2]); q=[float(x) for x in r[3:8]]; assert all(0<a<b<100 for a,b in zip(q,q[1:])),r
        rows.append(dict(method=F[sh][0],variant=v,mc_statistics='frozen' if r[1]=='frozen' else 'profiled',mass_GeV=m,median_limit_pb=q[2]*XS[m],minus1sigma_pb=q[1]*XS[m],plus1sigma_pb=q[3]*XS[m]))
    rows.sort(key=lambda r:([x[0] for x in F.values()].index(r['method']),r['variant'],r['mc_statistics'],r['mass_GeV'])); write('robustness_limits_all_variants.csv',rows)
