"""Alternative MC-reliability prescriptions, all on the existing counted working points (approximate likelihood; Combine where it exists)."""
from common import *; from likelihood import limit; from concurrent.futures import ProcessPoolExecutor; import multiprocessing as mp, pickle
NB=45
def nominal_J(T):
    """T: list of (B[3,NB],V[3,NB],S[11,3,NB]); returns per-mass limits, nominal MC-statistics treatment. Zero-signal categories are dropped per mass, as the card builder does."""
    out=np.zeros((len(T),11))
    for j,m in enumerate(M):
        s=np.stack([t[2][j] for t in T]); on=(s.sum(-1)>0)[...,None]; r=lambda x:x.reshape(len(T),-1); b=np.stack([t[0] for t in T])*on; v=np.stack([t[1] for t in T])*on
        out[:,j]=limit(r(s)*WS[m],r(b),r(v),r(s)*WS[m]**2)*XS[m]
    return out
def packed(k,keep=(0,1,2),bin_neff=None):
    P=pt(k); B=np.zeros((3,NB));V=np.zeros((3,NB));S=np.zeros((11,3,NB)); used=[]
    for c in keep:
        if bin_neff is None: g=P.g[c]
        else:                                            # merge upwards until the bin has the requested N_eff; the remainder joins the last bin
            b,v=WQ@P.q[c],(WQ**2)@P.q[c]; g=[];s=0
            for t in range(1,len(b)+1):
                if v[s:t].sum()>0 and b[s:t].sum()**2/v[s:t].sum()>=bin_neff: g.append((s,t)); s=t
            if g: g[-1]=(g[-1][0],len(b))
        if not g: continue
        used.append(c)
        for i,(x,y) in enumerate(g): q=P.q[c][:,x:y].sum(1); B[c,i]=WQ@q; V[c,i]=(WQ**2)@q; S[:,c,i]=P.s[c][:,x:y].sum(1)
    return (B,V,S),used,int(S.sum((1,2)).min()) if used else 0
def work(a): return nominal_J(a)
def run(jobs):
    """jobs: dict key -> packed templates"""
    K=list(jobs); ch=[K[i::64] for i in range(64)]; ch=[c for c in ch if c]
    with ProcessPoolExecutor(8) as ex: R=list(ex.map(work,[[jobs[k] for k in c] for c in ch]))
    return {k:l for c,r in zip(ch,R) for k,l in zip(c,r)}
TH=(5,10,12,15,20,25,30,45)
if __name__=='__main__':
    mp.set_start_method('fork'); jobs={}; meta={}
    for k in KEYS:
        ne=[float((WQ@q).sum()**2/((WQ**2)@q).sum()) if q.sum() else 0. for q in pt(k).q]
        for sub in {tuple(c for c in range(3) if ne[c]>=t) for t in(1e-9,)+TH}:
            if sub in((),(0,1,2)): continue
            t,u,n=packed(k,sub)
            if n>=25: jobs[k,'B',sub]=t; meta[k,'B',sub]=n
        for bn in(4,11.111,25):
            t,u,n=packed(k,(0,1,2),bn)
            if n>=25: jobs[k,'C',bn]=t; meta[k,'C',bn]=n
    print('templates',len(jobs)); R=run(jobs); pickle.dump((R,meta),open(HERE/'_presc.pkl','wb'))
