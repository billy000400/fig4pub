"""Light re-implementation of Combine's expected median asymptotic CLs limit for these cards.
One signal + one QCD template per panel; Asimov data = QCD template; q_A(mu)=1.96^2.
Nuisances: qcd_norm lnN 1.20, lumi lnN 1.016 (sig+qcd), and autoMCStats 10 0 1 as coded in
CMSHistErrorPropagator: QCD n_eff>10 -> one Gaussian on the total, whose error includes the
signal's (mu*e_s); QCD n_eff<=10 -> separate Poisson/Gaussian multipliers for signal AND QCD."""
import numpy as np
LN=np.log(1.2); LL=np.log(1.016); Z2=1.959964**2
def nll(mu,th,tl,D,fr):
    s,b,kb,ks,eb2,es2,pois,n=D
    Lm=np.exp(LL*tl)[:,None]; bn=np.exp(LN*th)[:,None]*Lm; c=b*bn; sc=mu[:,None]*Lm; a=sc*s
    V=a+c
    if fr:
        lam=np.maximum(V,1e-300); f=lam-np.where(n>0,n*np.log(lam),0)
    else:
        e=np.sqrt(eb2*bn**2+es2*sc**2); B=V+e*e; C=e*(V-n)
        x=-2*C/(B+np.sqrt(np.maximum(B*B-4*e*C,0))+1e-300)
        lg=np.maximum(V+e*x,1e-300); fg=lg-np.where(n>0,n*np.log(lg),0)+x*x/2
        # sparse bins: u=1-n/lambda; beta_i=k_i/(k_i+y_i u)
        lo=np.maximum(-np.minimum(kb/np.maximum(c,1e-300),ks/np.maximum(a,1e-300)),-50)*(1-1e-9); hi=np.ones_like(lo)
        for _ in range(32):
            u=(lo+hi)/2; l=a*ks/(ks+a*u)+c*kb/(kb+c*u); up=(1-u)*l>n; lo=np.where(up,u,lo); hi=np.where(up,hi,u)
        u=(lo+hi)/2; bs=ks/(ks+a*u); bb=kb/(kb+c*u); lp=np.maximum(a*bs+c*bb,1e-300)
        fp=lp-np.where(n>0,n*np.log(lp),0)+np.where(a>0,ks*(bs-1-np.log(np.maximum(bs,1e-300))),0)+np.where(b>0,kb*(bb-1-np.log(np.maximum(bb,1e-300))),0)
        f=np.where(pois,fp,fg)
    return f.sum(1)+th**2/2+tl**2/2
def prof(mu,D,fr,th,tl,nit=6):
    h=1e-3
    for _ in range(nit):
        F=lambda x,y:nll(mu,th+x,tl+y,D,fr)
        f0=F(0,0);fp=F(h,0);fm=F(-h,0);gp=F(0,h);gm=F(0,-h);x=F(h,h)
        g1=(fp-fm)/2/h;g2=(gp-gm)/2/h;H11=np.maximum((fp+fm-2*f0)/h/h,1.);H22=np.maximum((gp+gm-2*f0)/h/h,1.);H12=(x-fp-gp+f0)/h/h
        d=H11*H22-H12**2; H12=np.where(d<=.2,0,H12); d=H11*H22-H12**2
        th=th-np.clip((H22*g1-H12*g2)/d,-1,1); tl=tl-np.clip((H11*g2-H12*g1)/d,-1,1)
    return nll(mu,th,tl,D,fr),th,tl
def limit(s,b,vb,vs,frozen=False,it=18,sigstat=True,lo=1e-2,hi=3e3):
    s,b,vb,vs=[np.atleast_2d(x).astype(float) for x in(s,b,vb,vs)]
    if not sigstat: vs=vs*0
    # drop panels handled by caller; k = n_eff
    with np.errstate(all='ignore'):
        kb=np.where(vb>0,np.floor(b*b/vb+.5),0); ks=np.where(vs>0,np.maximum(np.floor(s*s/vs+.5),1),1e12)
    pois=(kb<=10)&(b>0); kbb=np.where(b>0,np.maximum(kb,1),1e12)
    vs=np.where(b>0,vs,0) 
    D=(s,b,kbb,ks,vb,vs,pois,b); T=len(s); z=np.zeros(T); f0=nll(z,z,z,D,frozen)
    lo=np.full(T,np.log(lo)); hi=np.full(T,np.log(hi)); th=z;tl=z
    for _ in range(it):
        m=(lo+hi)/2; f,_t,_l=prof(np.exp(m),D,frozen,z,z)
        up=2*(f-f0)>Z2; hi=np.where(up,m,hi); lo=np.where(up,lo,m)
    r=np.exp((lo+hi)/2); return np.where(s.sum(1)>0,r,np.inf)
