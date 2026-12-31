"""Bin table of the CMS baseline, same columns as template_bins_final.csv, including pThat slices.

The slice counts are a recount; the pair mass of a handful of events lies within float rounding of a bin edge,
so single bins may differ by one event from the official template, with the category totals unchanged."""
from common import *; from likelihood import limit
q=np.load(DATA/'cms_baseline_counts.npz')['qcd'].astype(float); T=collections.defaultdict(dict)
for r in csv.DictReader(open(DATA/'cms_baseline_final_templates.csv')): T[int(r['alpha']),r['process']][int(r['final_bin'])]=(int(r['raw']),float(r['sumw']),float(r['sumw2']))
rows=[];sl=[]; G=[groups(WQ@q[:,c,:NF[c]]) for c in range(3)]; LO_={}
arr=lambda c,p,i:np.array([T[c,p][k][i] if k in T[c,p] else 0. for k in range(len(G[c]))])
if __name__=='__main__':
    for j,m in enumerate(M):
        s=np.concatenate([arr(c,f'sig_m{m}',1) for c in range(3)]);vs=np.concatenate([arr(c,f'sig_m{m}',2) for c in range(3)]);b=np.concatenate([arr(c,'qcd',1) for c in range(3)]);v=np.concatenate([arr(c,'qcd',2) for c in range(3)]); n=len(s)
        A=np.vstack([np.ones(n),1-np.eye(n)]); L=limit(A*s,A*b,A*v,A*vs); LO_[m]=(L[1:]/L[0]-1,s**2/(b+v)/(s**2/(b+v)).sum(),L[0]*XS[m])
    print('J approx',gm([LO_[m][2] for m in M]),'Combine',gm(combine('cms'))); g=0; moved=0
    for c in range(3):
        for i,(x,y) in enumerate(G[c]):
            k=q[:,c,x:y].sum(1); B=WQ@k;V=(WQ**2)@k; t0=T[c,'qcd'][i]; assert abs(int(k.sum())-t0[0])<=1 and abs(B-t0[1])<=WQ.max(); moved+=int(k.sum())!=t0[0]; wm=WQ[k>0].max()
            d=dict(role='CMS baseline',architecture='CMS geometric pairing',alpha=AL[c],final_bin=i,m2j_lo=FE[c][x],m2j_hi=FE[c][y],fine_bins_merged=y-x,qcd_raw=int(k.sum()),qcd_sumw=B,qcd_sumw2=V,qcd_Neff=B*B/V,qcd_rel_stat_unc=math.sqrt(V)/B,qcd_expected_yield=B,largest_event_share_of_yield=wm/B,largest_event_share_of_sumw2=wm**2/V,heaviest_populated_slice=SL[int(np.flatnonzero(k>0)[0])],slices_populated=int((k>0).sum()))
            for m in M: t=T[c,f'sig_m{m}'].get(i,(0,0,0)); d[f'signal_raw_{m}']=t[0]; d[f'signal_yield_{m}']=t[1]; d[f'info_share_{m}']=LO_[m][1][g]; d[f'limit_increase_without_bin_{m}']=LO_[m][0][g]
            rows.append(d); g+=1; sl+=[dict(architecture='CMS geometric pairing',alpha=AL[c],final_bin=i,m2j_lo=FE[c][x],m2j_hi=FE[c][y],pthat_slice=SL[z],raw=int(k[z]),weight=WQ[z],sumw=k[z]*WQ[z],sumw2=k[z]*WQ[z]**2) for z in np.flatnonzero(k)]
    write('template_bins_cms.csv',rows); write('template_bins_cms_by_pthat_slice.csv',sl)
    n=np.array([r['qcd_raw'] for r in rows]); print('bins where one boundary event differs from the official template:',moved); print('bins',len(n),'raw=1,2,3,<5',[(n==x).sum() for x in(1,2,3)],(n<5).sum(),'info share of raw<5',np.mean([[r[f'info_share_{m}'] for r in rows if r['qcd_raw']<5] for m in M],0).sum())
