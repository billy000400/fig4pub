"""Phase 3.5: dependence of the limits on single simulated events and single bins (approximate likelihood; the largest cases go to Combine through influence_sets)."""
from missing import *; from concurrent.futures import ProcessPoolExecutor; import multiprocessing as mp
def removed(k,s,c,f):
    """templates after removing one QCD event of slice s from fine bin f of category c; bins are rebuilt with the nominal rule"""
    P=get(k); q=np.zeros((20,3,45)); g=np.zeros((11,3,45))
    if k=='cms':                       # signal is stored in the final bins only; the CMS bins never empty out here
        B=[x.copy() for x in P.b];V=[x.copy() for x in P.v]; i=next(i for i,(a,b) in enumerate(P.g[c]) if a<=f<b); B[c][i]-=WQ[s];V[c][i]-=WQ[s]**2; return None if B[c][i]<=0 else (P,B,V,P.sr)
    for x in range(3): q[:,x,:NF[x]]=P.q[x]; g[:,x,:NF[x]]=P.s[x]
    q[s,c,f]-=1; N=C0.Pt(k,q=q,sg=g); return N,N.b,N.v,N.sr
def ap(L): return approx(L)
def binjob(t):
    """three most informative bins at one mass: approximate share of the asymptotic information, and the limit without that bin"""
    lab,k,j=t; m=M[j]; P=get(k); out=[]; pad=lambda x:np.stack([np.pad(x(c),(0,NB-len(P.b[c]))) for c in range(3)]); s=pad(lambda c:P.sr[c][j]*WS[m]);b=pad(lambda c:P.b[c]);v=pad(lambda c:P.v[c])
    d=np.divide(s**2,b+v,out=np.zeros_like(b),where=b>0); share=d/d.sum(); top=np.argsort(-share.ravel())[:3]; TT=[(s,b,v)]
    for t in top: x=[y.copy() for y in(s,b,v)]; [y.ravel().__setitem__(int(t),0) for y in x]; TT.append(tuple(x))
    on=[(x[0].sum(1)>0)[:,None] for x in TT]; f=lambda i:np.stack([(x[i]*o).ravel() for x,o in zip(TT,on)]); S,B,V=f(0),f(1),f(2); l=limit(S,B,V,S*WS[m])
    for rk,(t,y) in enumerate(zip(top,l[1:])):
        c,i=divmod(int(t),NB); a,z=P.g[c][i]; u=np.flatnonzero(P.qs[c][:,i]); out.append(dict(method=lab,mass_GeV=m,rank=rk+1,alpha=AL[c],m_lo=FE[c][a],m_hi=FE[c][z],signal_raw=int(P.sr[c][j][i]),signal_yield=s[c,i],qcd_raw=int(P.n[c][i]),qcd_yield=b[c,i],qcd_Neff=b[c,i]**2/v[c,i],largest_weight_fraction=WQ[u[0]]/b[c,i],information_share=share[c,i],limit_change_without_bin=y/l[0]-1))
    return out
def jobs(k,wmin):
    """occupied (slice, category, fine bin) cells whose events weigh at least wmin or make up at least half of their final bin"""
    P=get(k); o=[]
    for c in range(3):
        for s in range(20):
            for f in np.flatnonzero(P.q[c][s]):
                i=next((i for i,(a,b) in enumerate(P.g[c]) if a<=f<b),None)
                if i is not None and (WQ[s]>=wmin or WQ[s]>=.5*P.b[c][i]): o.append((s,c,int(f)))
    return o
if __name__=='__main__':
    mp.set_start_method('fork'); rows=[]; bins=[]; summ=[]
    with ProcessPoolExecutor(8) as ex:
        for lab,k in five():
            P=get(k); base=approx([nominal_pack(k)])[0]; wmin=.9 if k!='cms' else 7.; J=jobs(k,wmin); T=[];K=[]
            for j in J:
                r=removed(k,*j)
                if r is not None and all(len(b) for b in r[1]): T.append(pack(*r[1:]));K.append(j)
            ch=[T[i::32] for i in range(32)]; L=np.zeros((len(T),11))
            for i,v in enumerate(ex.map(ap,[c for c in ch if c])): L[i::32]=v
            for (s,c,f),l in zip(K,L):
                x=l/base-1; i=int(np.argmax(abs(x))); rows.append(dict(method=lab,pthat_slice_GeV=SL[s],alpha=AL[c],m_lo=FE[c][f],m_hi=FE[c][f+1],events_in_cell=int(P.q[c][s,f]),weight=WQ[s],J_change=gm(l)/gm(base)-1,largest_limit_change=x[i],at_mass_GeV=M[i],**{f'change_m{m}':y for m,y in zip(M,x)}))
            for x in ex.map(binjob,[(lab,k,j) for j in range(11)]): bins+=x
            x=[r for r in rows if r['method']==lab]; w=max(x,key=lambda r:abs(r['J_change'])); w5=max(x,key=lambda r:abs(r['change_m500'])); summ.append(dict(method=lab,single_event_removals_tested=len(x),minimum_weight_tested=wmin,largest_J_change=w['J_change'],J_event=f"{w['pthat_slice_GeV']} alpha {w['alpha']} m2j {w['m_lo']:.0f}-{w['m_hi']:.0f}",largest_change_at_500=w5['change_m500'],event_at_500=f"{w5['pthat_slice_GeV']} alpha {w5['alpha']} m2j {w5['m_lo']:.0f}-{w5['m_hi']:.0f}",largest_change_any_mass=max((abs(r['largest_limit_change']) for r in x)),removals_changing_J_over_1pct=sum(abs(r['J_change'])>.01 for r in x),removals_changing_J_over_3pct=sum(abs(r['J_change'])>.03 for r in x))); print(summ[-1],flush=True)
    write('single_event_removal.csv',sorted(rows,key=lambda r:-abs(r['J_change']))); write('sensitive_bins.csv',bins); write('single_event_summary.csv',summ)
