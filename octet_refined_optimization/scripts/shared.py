"""Shared definitions of the refined optimization. Extends the counts and limits of ../../octet_optimization_diagnostics (read only)."""
import sys, os
from pathlib import Path
_H=Path(__file__).resolve().parent; _D=_H.parents[1]/'octet_optimization_diagnostics'/'scripts'; sys.path.append(str(_D)); sys.dont_write_bytecode=True
import common as C0
from common import *
HERE,DATA,FIG,OUT=_H,_H.parent/'data',_H.parent/'figures',_H.parent; C0.OUT=OUT; OLD=set(C0.KEYS); OLD_COMBINE={k for k,mo in C0.LIM if mo=='nominal'}
def _load():
    global QC,SC,KEYS
    f=DATA/'counts_refined_grid.npz'
    if not f.exists(): return
    z=np.load(f); K=[(str(a),(float(d),float(p),float(s))) for a,d,p,s in zip(z['arch'],z['dR'],z['DP'],z['PS'])]; new=[i for i,k in enumerate(K) if k not in C0.IX]
    QC=np.concatenate([C0.QC,z['qcd'][new]]); SC=np.concatenate([C0.SC,z['signal'][new]]); KEYS=C0.KEYS+[K[i] for i in new]
    C0.QC,C0.SC,C0.KEYS=QC,SC,KEYS; C0.IX.update({k:i for i,k in enumerate(KEYS)})
    g=DATA/'combine_limits_refined_grid.csv'
    if g.exists():
        for r in csv.DictReader(open(g)): C0.LIM[(r['architecture'],(float(r['dR_max']),float(r['DP_min']),float(r['PS_min']))),r['mode']][int(r['mass_GeV'])]=float(r['median_limit_pb'])
    a=DATA/'approximate_objectives.csv'
    if a.exists():
        for r in csv.DictReader(open(a)): C0.APP.setdefault((r['architecture'],(float(r['dR_max']),float(r['DP_min']),float(r['PS_min']))),float(r['J_approx_pb']) if r['J_approx_pb'] else INF)
_load(); IX=C0.IX; LIM=C0.LIM; APP=C0.APP
def pts(branch,arch): return [k for k in KEYS if k[0]==arch and bool(k[1][2])==bool(branch)]
def pt(k): return C0.pt(k)
def ok(k,s=0,b=0): p=pt(k); return p.valid and p.minsig>=max(s,1) and p.minneff>=b*(1-1e-9)
_z=np.load(_D.parent/'data'/'cms_baseline_counts.npz')['qcd']
class Cms:
    """CMS baseline with the interface of a working point. QCD per slice is a recount (4 of 100 bins differ by one edge event); n,b,v are the official templates."""
    def __init__(s):
        T=collections.defaultdict(dict)
        for r in csv.DictReader(open(_D.parent/'data'/'cms_baseline_final_templates.csv')): T[int(r['alpha']),r['process']][int(r['final_bin'])]=(int(r['raw']),float(r['sumw']),float(r['sumw2']))
        s.k='cms'; s.valid=True; s.q=[_z[:,c,:NF[c]].astype(float) for c in range(3)]; s.g=[groups(WQ@x) for x in s.q]
        f=lambda c,p,i:np.array([T[c,p].get(j,(0,0.,0.))[i] for j in range(len(s.g[c]))],float)
        s.qs=[np.stack([x[:,a:b].sum(1) for a,b in g],1) for x,g in zip(s.q,s.g)]; s.n=[f(c,'qcd',0) for c in range(3)]; s.b=[f(c,'qcd',1) for c in range(3)]; s.v=[f(c,'qcd',2) for c in range(3)]
        s.sr=[np.stack([f(c,f'sig_m{m}',0) for m in M]) for c in range(3)]; s.nsig=np.array([sum(x[j].sum() for x in s.sr) for j in range(11)]); s.minsig=int(s.nsig.min()); s.neff=[float(b.sum()**2/v.sum()) for b,v in zip(s.b,s.v)]; s.minneff=min(s.neff); s.J=s.Jc=gm(combine('cms'))
    edges=C0.Pt.edges; arr=C0.Pt.arr
CMSP=Cms()
def get(k): return CMSP if k=='cms' else pt(k)
def cutr(k): return dict(architecture=k[0],dR_max=k[1][0],DP_min=k[1][1],PS_min=k[1][2])
# ---- packed templates and approximate limits
from likelihood import limit
NB=46
def pack(B,V,S):
    b=np.zeros((3,NB));v=np.zeros((3,NB));s=np.zeros((11,3,NB))
    for c in range(3): n=len(B[c]); b[c,:n]=B[c]; v[c,:n]=V[c]; s[:,c,:n]=S[c]
    return b,v,s
def approx(T,frozen=False,trim=True):
    """per-mass approximate limits [pb] of packed templates (QCD yield, QCD sumw2, raw signal)"""
    out=np.zeros((len(T),11)); r=lambda x:x.reshape(len(T),-1); B=np.stack([t[0] for t in T]);V=np.stack([t[1] for t in T])
    for j,m in enumerate(M):
        s=np.stack([t[2][j] for t in T]); on=((s.sum(-1)>0) if trim else (B.sum(-1)>0))[...,None]; out[:,j]=limit(r(s)*WS[m],r(B*on),r(V*on),r(s)*WS[m]**2,frozen=frozen)*XS[m]
    return out
def nominal_pack(k): P=get(k); return pack(P.b,P.v,P.sr)
def tag(p): return 'dr'+('Inf' if math.isinf(p[0]) else f'{p[0]:.1f}'.replace('.','p'))+f'_det{p[1]:g}'.replace('.','p')+(f'_cls{p[2]:g}'.replace('.','p') if p[2] else '')
def label(k): return 'cms_baseline' if k=='cms' else f'{k[0]}_{tag(k[1])}'
# ---- the five methods of the comparison
STRAT=[('original','assignment_only'),('pairwise','assignment_only'),('original','classification'),('pairwise','classification')]
def five():
    """fixed nominal working points, in the order CMS, original/pairwise assignment only, original/pairwise with classification"""
    R={(r['architecture'],r['strategy']):r for r in csv.DictReader(open(OUT/'refined_nominal_working_points.csv'))}; f=lambda x,n:n if x=='none' else float(x)
    return [('CMS baseline','cms')]+[(f'{a} {s}'.replace('_',' '),(a,(f(R[a,s]['dR_max'],INF),f(R[a,s]['DP_min'],0.),f(R[a,s]['PS_min'],0.)))) for a,s in STRAT]
SHORT=['cms','original_assign','pairwise_assign','original_class','pairwise_class']
