"""Phase 3.4: what the zero-survivor slices could hold. Binomial bounds, extrapolations, and the templates with the additions."""
from shared import *
SMP={r['pthat_slice_GeV']:r for r in csv.DictReader(open(OUT/'qcd_slice_samples.csv'))}; NR=np.array([int(SMP[s]['events_available']) for s in SL]); NP_=np.array([int(SMP[s]['pass_preselection']) for s in SL])
eps95=lambda N:1-.05**(1/N) if N>0 else 1.
VARIANTS=('carried slope','free slope','constant')
def shape(P,k,s,c):
    """normalised final-bin shape for slice s, category c, taken from the same slice at a looser threshold when it has events there, otherwise from the nearest populated slice"""
    src=P.qs[c].astype(float)
    if k!='cms' and k[1][2]:
        r=(k[0],k[1][:2]+(.98,)); q=QC[IX[r]][:,c,:NF[c]].astype(float); src=np.stack([q[:,a:b].sum(1) for a,b in P.g[c]],1)
    for t in list(range(s,20)):
        if src[t].sum()>0: return src[t]/src[t].sum()
    return P.b[c]/P.b[c].sum()
def extrapolated(k,variant):
    """expected yield [slice, category] of the zero-survivor slices.
    Classification: retention from P(S)>0.98 (qcd_extrapolation.filled). Slices with nothing there, CMS and assignment only: acceptance after preselection of the next populated slice, times the preselected events."""
    P=get(k); n=np.stack([x.sum(1) for x in P.q],1); Y=np.zeros((20,3)); F=None
    if k!='cms' and k[1][2]>=.98:
        import qcd_extrapolation as qx; F=qx.filled(k,variant)
    acc=n/np.maximum(NP_,1)[:,None]
    for c in range(3):
        for s in range(20):
            if n[s,c]: continue
            y=float(F[s,c].sum())*WQ[s] if F is not None else 0.
            if y==0:                                     # nothing at the looser threshold either
                t=next(t for t in range(s+1,20) if n[t,c]>0) if n[s:,c].sum() else s
                a=acc[t,c]*(F[t,c].sum()/max(n[t,c],1) if F is not None and n[t,c] and variant=='constant' else 1.); y=a*NP_[s]*WQ[s]
            Y[s,c]=y
    return Y
def with_addition(k,Y,mcstat=True):
    """final templates plus the yields Y[slice,category]; sumw2 grows by w*Y, as for simulated events of that slice"""
    P=get(k); B=[x.copy() for x in P.b]; V=[x.copy() for x in P.v]
    for c in range(3):
        for s in np.flatnonzero(Y[:,c]): h=Y[s,c]*shape(P,k,s,c); B[c]+=h; V[c]+=(h*WQ[s] if mcstat else 0)
    return B,V
