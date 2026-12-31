"""Small checks with the approximate likelihood: (a) categories without signal kept or removed, (b) information in the mass shape."""
from common import *; from likelihood import limit
f=lambda h,on:np.concatenate([np.asarray(h[c],float) for c in on]); rows=[]
for br in(0,1):
    for a in ARCH:
        for R,t in((SIGONLY,'signal-only'),(JOINT,'signal+QCD')):
            k=(a,R[br,a]); P=pt(k); one=lambda h:[np.array([x.sum()]) for x in h]
            for j,m in enumerate(M):
                S=[P.sr[c][j]*WS[m] for c in range(3)]; VS=[P.sr[c][j]*WS[m]**2 for c in range(3)]; on=[c for c in range(3) if S[c].sum()>0]; g=lambda S,B,V,W,o,**z:float(limit(f(S,o)[None],f(B,o)[None],f(V,o)[None],f(W,o)[None],**z)[0]*XS[m])
                rows.append(dict(cut(k),criterion=t,mass_GeV=m,categories_without_signal=3-len(on),limit_all_categories_pb=g(S,P.b,P.v,VS,(0,1,2)),limit_only_categories_with_signal_pb=g(S,P.b,P.v,VS,on),limit_frozen_binned_pb=g(S,P.b,P.v,VS,on,frozen=True),limit_frozen_one_bin_per_category_pb=g(one(S),one(P.b),one(P.v),one(VS),on,frozen=True)))
            r=rows[-11:]; q=lambda n:gm([x[n] for x in r]); print(k[0][:4],name(k[1]),t,'trim/keep-1 max',max((abs(x['limit_only_categories_with_signal_pb']/x['limit_all_categories_pb']-1) for x in r)),'n masses with empty-signal cat',sum(x['categories_without_signal']>0 for x in r),'shape gain frozen %.2f'%(q('limit_frozen_one_bin_per_category_pb')/q('limit_frozen_binned_pb')))
write('likelihood_checks.csv',rows)
