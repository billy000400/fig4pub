"""Section 1 and 4: score distributions, ROC, calibration, matched-efficiency comparison."""
from common import *
H=np.load(DATA/'score_histograms.npz'); LG=np.linspace(-16,18,1701); C=1/(1+np.exp(-LG))
ql=lambda a,st:H[f'{a}|qcd|{st}|logit'].astype(float); sl=lambda a,st:H[f'{a}|sig|{st}|logit'].astype(float)
NSTAGE=lambda a,st:(ql(a,st).sum(1),sl(a,st).sum(1))
tail=lambda h:np.cumsum(h[...,::-1],-1)[...,::-1]             # events with logit >= left edge
THR=[.5,.9,.95,.98,.99,.995,.998,.999,.9995,.9998,.9999,.99995,.99998]
def at(cum,x): return np.array([np.interp(math.log(x/(1-x)),LG[:-1],c) for c in np.atleast_2d(cum)])
rows=[];roc=[]
if __name__=='__main__':
    for st in('presel','presel_fit','common','common_fit','own','own_fit'):
        for a in ARCH:
            Q,S=ql(a,st),sl(a,st); QT,ST=tail(Q),tail(S); n0=NSTAGE(a,'presel'); wq=WQ@QT; wq2=(WQ**2)@QT
            for x in THR:
                q=at(QT,x); s=at(ST,x); b=float(WQ@q); 
                rows.append(dict(stage=st,architecture=a,P_threshold=x,qcd_raw=round(q.sum()),qcd_yield=b,qcd_Neff=b*b/float((WQ**2)@q) if q.sum() else 0.,qcd_eff_within_stage=b/float(WQ@QT[:,0]),qcd_eff_vs_preselection=b/float(WQ@n0[0]),signal_eff_equal_mass_within_stage=float(np.mean(s/ST[:,0])),signal_eff_equal_mass_vs_preselection=float(np.mean(s/n0[1])),**{f'signal_eff_{m}_within_stage':float(s[j]/ST[j,0]) for j,m in enumerate(M)}))
            # AUC with physical weights and with equal pThat-slice weights
            for w,nm in((WQ,'physical'),(np.where(Q.sum(1)>0,1/np.maximum(Q.sum(1),1),0)*(np.arange(20)>=2),'equal per slice, pThat>200')):
                qh=w@Q; qh=qh/qh.sum(); lo=np.cumsum(qh)-qh/2
                for j in[None]+list(range(11)):
                    sh=(S/S.sum(1,keepdims=True)).mean(0) if j is None else S[j]/S[j].sum(); sc=np.cumsum(sh[::-1])[::-1]; qc=np.cumsum(qh[::-1])[::-1]
                    r=dict(stage=st,architecture=a,qcd_weighting=nm,signal='equal-mass mixture' if j is None else M[j],AUC=float((sh*lo).sum()))
                    for e in(.5,.3,.2,.1,.05,.02): 
                        b=np.interp(e,sc[::-1],qc[::-1]); r[f'rejection_at_sig_eff_{e:g}']=1/b if b>0 else None
                    roc.append(r)
    write('score_threshold_efficiencies.csv',rows); write('score_roc_summary.csv',roc)
    for st in('presel','common_fit'):
        for r in roc:
            if r['stage']==st and r['signal'] in('equal-mass mixture',500,1000,1500): print(st,r['architecture'][:4],r['qcd_weighting'][:8],r['signal'],'AUC %.4f'%r['AUC'],{k[-3:]:round(v,1) for k,v in r.items() if k.startswith('rej') and v})
    print('--- calibration in the common stage: same threshold')
    for x in THR:
        o,p=[next(r for r in rows if r['stage']=='common_fit' and r['architecture']==a and r['P_threshold']==x) for a in ARCH]
        print(x,'QCD eff o/p %.3g %.3g'%(o['qcd_eff_within_stage'],p['qcd_eff_within_stage']),'sig eff %.3g %.3g'%(o['signal_eff_equal_mass_within_stage'],p['signal_eff_equal_mass_within_stage']),'raw',o['qcd_raw'],p['qcd_raw'],'Neff %.0f %.0f'%(o['qcd_Neff'],p['qcd_Neff']))
    # equal QCD yield -> signal efficiency ratio; and equal thresholds translation
    mt=[]
    for st in('common_fit',):
        for B in(1e6,3e5,1e5,5e4,2e4,1e4,5e3,3e3,2e3,1e3,5e2,2e2):
            d=dict(stage=st,matched_qcd_yield=B); e={}
            for a in ARCH:
                QT,ST=tail(ql(a,st)),tail(sl(a,st)); y=WQ@QT; i=np.interp(-B,-y,np.arange(len(y))); L=np.interp(i,np.arange(1700),LG[:-1]); s=np.array([np.interp(i,np.arange(1700),t) for t in ST]); e[a]=s; q=np.array([np.interp(i,np.arange(1700),t) for t in QT]); d[f'{a}_1_minus_P']=1/(1+math.exp(L)); d[f'{a}_qcd_raw']=q.sum(); d[f'{a}_qcd_Neff']=B*B/float((WQ**2)@q)
                for j,m in enumerate(M): d[f'{a}_signal_events_{m}']=s[j]
            r=e[O]/e[PW]; d['signal_ratio_original_over_pairwise_geomean']=gm(np.maximum(r,1e-9)); mt.append(d); print('B',B,'1-P o %.2g p %.2g'%(d['original_1_minus_P'],d['pairwise_1_minus_P']),'raw',round(d['original_qcd_raw']),round(d['pairwise_qcd_raw']),'Neff',round(d['original_qcd_Neff']),round(d['pairwise_qcd_Neff']),'sig ratio o/p',np.round(r,2),'gm %.3f'%d['signal_ratio_original_over_pairwise_geomean'])
    write('matched_background_comparison.csv',mt)
