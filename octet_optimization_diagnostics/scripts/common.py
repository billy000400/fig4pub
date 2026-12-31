"""Shared definitions of the diagnostic study. Reads only ../data and the sibling optimisation study."""
import csv, math, os, sys, collections, warnings
from pathlib import Path
import numpy as np
warnings.filterwarnings('ignore')
HERE=Path(__file__).resolve().parent; DATA=HERE.parent/'data'; FIG=HERE.parent/'figures'; OUT=HERE.parent
M=[500,600,700,800,900,1000,1100,1200,1300,1400,1500]; ARCH=('original','pairwise'); O,PW=ARCH; INF=math.inf
AL=['0.15-0.25','0.25-0.35','0.35-0.50']; START=(0,5,7)          # first fine mass bin of each alpha category
E9=np.array([354,386,419,453,489,526,565,606,649,693,740,788,838,890,944,1000,1058,1118,1181,1246,1313,1383,1455,1530,1607,1687,1770,1856,1945,2037,2132,2231,2332,2438,2546,2659,2775,2895,3019,3147,3279,3416,3558,3704,3854,4010],float)
FE=[E9[i:] for i in START]; NF=[len(e)-1 for e in FE]
_w=list(csv.DictReader(open(DATA/'event_weights.csv')))
SL=[r['sample'] for r in _w if r['process']=='qcd']; WQ=np.array([float(r['weight_per_event_355fb']) for r in _w if r['process']=='qcd'])
WS={int(r['sample']):float(r['weight_per_event_355fb']) for r in _w if r['process']=='signal'}; XS={int(r['sample']):float(r['generated_cross_section_pb']) for r in _w if r['process']=='signal'}
xs=np.array([XS[m] for m in M]); gm=lambda v:float(np.exp(np.mean(np.log(np.asarray(v,float)))))
_z=np.load(DATA/'counts_all_working_points.npz'); QC,SC=_z['qcd'],_z['signal']      # [point, slice|mass, alpha, fine bin]
KEYS=[(str(a),(float(d),float(p),float(s))) for a,d,p,s in zip(_z['arch'],_z['dR'],_z['DP'],_z['PS'])]; IX={k:i for i,k in enumerate(KEYS)}
LIM=collections.defaultdict(dict)
for r in csv.DictReader(open(DATA/'combine_limits_all_points.csv')):
    k='cms' if r['architecture']=='cms' else (r['architecture'],(float(r['dR_max']),float(r['DP_min']),float(r['PS_min'])))
    LIM[k,r['mode']][int(r['mass_GeV'])]=float(r['median_limit_pb'])
def combine(k,mode='nominal'):
    d=LIM.get((k,mode)); return np.array([d[m] for m in M]) if d else None
APP={}
for r in csv.DictReader(open(OUT.parent/'octet_final_optimization'/'octet_final_working_points.csv')):
    f=lambda x,n:n if x in('none','') else float(x)
    APP[r['architecture'],(f(r['dR_max'],INF),f(r['DP_min'],0.),f(r['PS_min'],0.))]=f(r['J_screening_pb'],INF)
def groups(b):
    """Final bins: fine bins merged from the left until the weighted QCD content is non-zero; a trailing empty tail is dropped."""
    g=[];s=0
    for t in range(1,len(b)+1):
        if b[s:t].sum()>0: g.append((s,t)); s=t
    return g
class Pt:
    """Templates of one working point, from raw counts."""
    def __init__(s,k,q=None,sg=None):
        s.k=k; q=QC[IX[k]] if q is None else q; sg=SC[IX[k]] if sg is None else sg
        s.q=[q[:,c,:NF[c]].astype(float) for c in range(3)]; s.s=[sg[:,c,:NF[c]].astype(float) for c in range(3)]
        s.g=[groups(WQ@x) for x in s.q]; s.valid=all(s.g); rb=lambda x,g:np.stack([x[...,a:b].sum(-1) for a,b in g],-1) if g else np.zeros(x.shape[:-1]+(0,))
        s.qs=[rb(x,g) for x,g in zip(s.q,s.g)]          # [slice, final bin] raw
        s.n=[x.sum(0) for x in s.qs]; s.b=[WQ@x for x in s.qs]; s.v=[(WQ**2)@x for x in s.qs]; s.sr=[rb(x,g) for x,g in zip(s.s,s.g)]   # signal raw [mass, final bin]
        s.neff=[float(b.sum()**2/v.sum()) if v.sum()>0 else 0. for b,v in zip(s.b,s.v)]; s.minneff=min(s.neff)
        s.nsig=np.array([sum(x[j].sum() for x in s.sr) for j in range(11)]); s.minsig=int(s.nsig.min())
        s.Jc=gm(combine(k)) if combine(k) is not None else None; s.Ja=APP.get(k,INF); s.J=s.Jc or s.Ja
    def edges(s,c): return [(FE[c][a],FE[c][b-1+0] if False else FE[c][b]) for a,b in s.g[c]]
    def arr(s,m):
        """signal yield, qcd yield, qcd sumw2, signal sumw2, category index for categories holding signal"""
        j=M.index(m); P=[c for c in range(3) if s.sr[c][j].sum()>0]
        S=np.concatenate([s.sr[c][j] for c in P])
        return S*WS[m],np.concatenate([s.b[c] for c in P]),np.concatenate([s.v[c] for c in P]),S*WS[m]**2,np.concatenate([np.full(len(s.b[c]),c) for c in P])
def pts(branch,arch): return [k for k in KEYS if k[0]==arch and bool(k[1][2])==bool(branch)]
_P={}
def pt(k):
    if k not in _P: _P[k]=Pt(k)
    return _P[k]
def ok(k,s=0,b=0): p=pt(k); return p.valid and p.minsig>=max(s,1) and p.minneff>=b*(1-1e-9)
def name(p): return f"{'none' if math.isinf(p[0]) else '%g'%p[0]}/{'none' if p[1]==0 else '%g'%p[1]}"+(f"/{p[2]:g}" if p[2] else '')
SIGONLY={(0,O):(1.4,.7,0.),(0,PW):(1.6,.7,0.),(1,O):(3.,.3,.99995),(1,PW):(3.5,.5,.9995)}
JOINT={(0,O):(1.4,.5,0.),(0,PW):(1.8,.8,0.),(1,O):(3.,0.,.9999),(1,PW):(3.5,.3,.998)}
def write(name_,rows):
    k=list(dict.fromkeys(c for r in rows for c in r)); f=lambda x:'' if x is None else f'{x:.7g}' if isinstance(x,(float,np.floating)) else x
    with open(OUT/name_,'w',newline='') as h:
        w=csv.DictWriter(h,k,lineterminator='\n'); w.writeheader(); w.writerows({c:f(r.get(c)) for c in k} for r in rows)
    print(name_,len(rows))
def cut(k): d,p,s=k[1]; return dict(architecture=k[0],dR_max='none' if math.isinf(d) else d,DP_min=p or 'none',PS_min=s or 'none')
