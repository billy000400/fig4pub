"""Phase 3.4 B: validation of the extrapolation where slices are populated: predicted (leaving the slice out) against simulated yields, at the selected (dR, DP) and looser thresholds."""
from missing import *; import qcd_extrapolation as qx
def loo(n,N,s,variant,sl=None):
    """retention of slice s predicted from the other slices"""
    x=n.astype(float).copy(); X=N.astype(float).copy(); x[s]=X[s]=0; return qx.fit(x,X,0. if variant=='constant' else sl)[0][s]
if __name__=='__main__':
    rows=[]
    for lab,k in five()[3:]:
        a,(d,dp,_)=k
        for ps in(.99,.995,.998,.999,.9995,.9998,.9999,.99995):
            kk=(a,(d,dp,ps)); r=(a,(d,dp,.98))
            if kk not in IX or ps>k[1][2]: continue
            for c in range(3):
                n,N=QC[IX[kk]][:,c].sum(1),QC[IX[r]][:,c].sum(1)
                for s in range(2,7):
                    if N[s]<20 or n.sum()==0: continue
                    for v in('free slope','constant'): e=N[s]*loo(n,N,s,v); rows.append(dict(method=lab,PS_min=ps,alpha=AL[c],pthat_slice_GeV=SL[s],raw_at_0p98=int(N[s]),raw_simulated=int(n[s]),raw_predicted=e,assumption=v))
    # acceptance of the preselected events, slice by slice, for all five methods
    write('extrapolation_validation.csv',rows)
    for v in('free slope','constant'):
        for lab in dict.fromkeys(r['method'] for r in rows):
            for t,f in(('populated >=5 expected',lambda r:r['raw_predicted']>=5),('sparse <5 expected',lambda r:r['raw_predicted']<5)):
                x=[r for r in rows if r['assumption']==v and r['method']==lab and f(r)]; o,e=sum(r['raw_simulated'] for r in x),sum(r['raw_predicted'] for r in x); print(v,lab,t,len(x),'simulated',o,'predicted %.1f'%e,'chi2/n %.2f'%(sum((r['raw_simulated']-r['raw_predicted'])**2/r['raw_predicted'] for r in x)/max(len(x),1)))
