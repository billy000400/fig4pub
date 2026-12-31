"""All figures of the refined study. `python3 figures.py [name ...]`. Files pub_* are candidates for the paper, exp_* are diagnostics."""
from shared import *; import robustness_tables as RT, publication_style as ps; import matplotlib.pyplot as plt; from matplotlib.colors import LogNorm, Normalize; from matplotlib.lines import Line2D
ps.use_style(); F5=five(); LB=[l for l,_ in F5]; K5=dict(F5); COL=dict(zip(LB,[ps.PALETTE[x] for x in('cms','vanilla','pairwise','vanilla','pairwise')])); MK=dict(zip(LB,'^osos')); LS=dict(zip(LB,['-','--','--','-','-']))
NM=dict(zip(LB,['CMS baseline','Original, assignment only','Pairwise, assignment only','Original, with classification','Pairwise, with classification'])); X=np.array(M,float); HR=r'355 fb$^{-1}$ (13.6 TeV)'; HL='Delphes simulation'
def rd(n): return list(csv.DictReader(open(OUT/n)))
def line(ax,l,y,**z):
    a='assignment' in l; o=dict(color=COL[l],marker=MK[l],ls=LS[l],mfc='white' if a else COL[l],mec=COL[l],mew=1.5,label=NM[l]); o.update(z); return ax.plot(X,y,**o)
def two(h=(2.4,1),size=(7.5,8)): f,a=plt.subplots(2,1,figsize=size,sharex=True,gridspec_kw=dict(height_ratios=h,hspace=.05)); return f,a
def done(f,n,tight=True): ps.save(f,FIG/n,tight=tight); plt.close(f); print(n)
def xm(ax): ax.set_xlabel(ps.MASS_LABEL['octet']); ax.set_xlim(450,1550)
YL=r'95% CL expected limit on $\sigma$ [pb]'
def limits():
    f,(a,b)=two(); c=combine('cms')
    for l,k in F5: line(a,l,combine(k)); line(b,l,combine(k)/c)
    a.set_yscale('log'); a.set_ylabel(YL); a.set_ylim(.0015,20); ps.annotate(a,HL,HR); ps.legend(a,'upper right',(.97,.97)); b.axhline(1,c='k',lw=.8); b.set_yscale('log'); b.set_ylim(.06,5); b.set_yticks([.1,.3,1,3]); b.set_yticklabels(['0.1','0.3','1','3']); b.set_ylabel('Limit / CMS'); xm(b); done(f,'pub_fig1_limits_all_methods')
def arch():
    for s,t in((1,'assignment_only'),(3,'with_classification')):
        f,(a,b)=two(); o,p=F5[s],F5[s+1]
        for l,k in(F5[0],o,p):
            line(a,l,combine(k)); d={r['mass_GeV']:r for r in rd('robustness_limits_all_variants.csv') if r['method']==l and r['variant']=='nominal' and r['mc_statistics']=='profiled'}; a.fill_between(X,[float(d[str(m)]['minus1sigma_pb']) for m in M],[float(d[str(m)]['plus1sigma_pb']) for m in M],color=COL[l],alpha=.15,lw=0)
        a.set_yscale('log'); a.set_ylabel(YL); a.set_ylim(.0015,20); ps.annotate(a,HL,HR); ps.legend(a,'upper right',(.97,.97)); a.text(.04,.05,r'bands: $\pm1\sigma$ expected',transform=a.transAxes,fontsize=14)
        for mc,ls_,lab in(('profiled','-','nominal'),('frozen',':','MC statistics frozen')): b.plot(X,RT.L(o[0],'nominal',mc)/RT.L(p[0],'nominal',mc),color='k',ls=ls_,marker='o' if ls_=='-' else None,label=lab)
        b.axhline(1,c='k',lw=.8); b.set_ylabel('Original /\npairwise limit'); b.set_ylim(0,max(2.2,b.get_ylim()[1]*1.25)); ps.legend(b,'upper right',(.98,.96),fontsize=13); xm(b); done(f,f'pub_fig2_architectures_{t}')
def gain():
    f,a=ps.canvas()
    for i,n in((1,'Original'),(2,'Pairwise')):
        u,v=LB[i],LB[i+2]
        for mc,ls_ in(('profiled','-'),('frozen',':')): a.plot(X,RT.L(u,'nominal',mc)/RT.L(v,'nominal',mc),color=COL[u],marker=MK[u] if ls_=='-' else None,ls=ls_,label=n+(', MC statistics frozen' if ls_==':' else ', nominal'))
    a.axhline(1,c='k',lw=.8); a.set_ylabel('Limit without / with classification'); xm(a); a.set_ylim(0,a.get_ylim()[1]*1.35); ps.annotate(a,HL,HR); ps.legend(a,'upper left',(.04,.96)); done(f,'pub_fig3_classification_gain')
def lab(v): return 'none' if v in(0,INF) else '%g'%v
def landscapes():
    from screen import strategy
    for s,(x,y) in((0,(1,0)),(1,(2,0))):
        fig,ax=plt.subplots(1,2,figsize=(17,6.2) if s else (15,6.2),sharey=True); xs_=sorted({k[1][x] for k in KEYS if bool(k[1][2])==bool(s) and(not s or k[1][2]>=.998)}); ys=sorted({k[1][y] for k in KEYS if bool(k[1][2])==bool(s) and k[1][0]>=(2 if s else 1.2)}); vm=None
        for a,(l,k) in zip(ax,F5[1+2*s:3+2*s]):
            Z=np.full((len(ys),len(xs_)),np.nan); H=np.full_like(Z,np.nan)
            for c in strategy(s,k[0]):
                if bool(c[1][2])!=bool(s) or c[1][x] not in xs_ or c[1][y] not in ys: continue
                i,j=ys.index(c[1][y]),xs_.index(c[1][x]); J=pt(c).J; 
                if not np.isfinite(J): continue
                T=Z if ok(c,25) else H; T[i,j]=np.nanmin([T[i,j],J])
            b=np.nanmin(Z); im=a.imshow(Z/b,origin='lower',aspect='auto',cmap='viridis_r',norm=LogNorm(1,2.5))
            for i in range(len(ys)):
                for j in range(len(xs_)):
                    v=Z[i,j]/b if np.isfinite(Z[i,j]) else H[i,j]/b
                    if np.isfinite(v): a.text(j,i,('%.2f'%v) if np.isfinite(Z[i,j]) else '(%.2f)'%v,ha='center',va='center',fontsize=8.5 if s else 12,color='white' if np.isfinite(Z[i,j]) and v>1.5 else 'black' if np.isfinite(Z[i,j]) else '0.45')
            a.add_patch(plt.Rectangle((xs_.index(k[1][x])-.5,ys.index(k[1][y])-.5),1,1,fill=False,ec='#d62728',lw=3)); a.set_xticks(range(len(xs_))); a.set_xticklabels([lab(v) for v in xs_],rotation=60 if s else 0,fontsize=11 if s else 13); a.set_yticks(range(len(ys))); a.set_yticklabels([lab(v) for v in ys]); a.tick_params(which='both',length=0); a.set_xlabel('Minimum $P(S)$' if s else 'Minimum detection probability'); a.set_title(NM[l]+f', best J = {b:.4f} pb',fontsize=15)
        ax[0].set_ylabel(r'Maximum $\Delta R$'); fig.subplots_adjust(wspace=.05,right=.9); cb=fig.colorbar(im,cax=fig.add_axes([.915,.12,.012,.76])); cb.set_label('J / best J'); cb.set_ticks([1,1.2,1.5,2,2.5]); cb.set_ticklabels(['1','1.2','1.5','2','2.5']); cb.ax.minorticks_off(); done(fig,'exp_landscape_'+('classification' if s else 'assignment_only'))
def threshold():
    f,(a,b)=two((1.5,1)); 
    for l,k in F5[3:]:
        d=[r for r in rd('one_dimensional_scans.csv') if r['method']==l and r['axis']=='PS_min' and float(r['value'])>=.99 and r['J_pb']]; u=np.array([1-float(r['value']) for r in d]); J=np.array([float(r['J_pb']) for r in d]); e=np.array([r['status']=='eligible' for r in d]); C=np.array([r['source']=='Combine' for r in d]); g=np.array([r['selected']=='1' for r in d])
        a.plot(u,J,color=COL[l],lw=1,alpha=.5); a.plot(u[e&C],J[e&C],MK[l],color=COL[l],label=NM[l]); a.plot(u[e&~C],J[e&~C],MK[l],mfc='white',mec=COL[l],mew=1.5); a.plot(u[~e],J[~e],'x',color=COL[l],mew=2); a.plot(u[g],J[g],MK[l],ms=17,mfc='none',mec='#d62728',mew=2)
        b.plot(u,[min(float(r[f'QCD_Neff_{c}']) for c in AL) for r in d],color=COL[l],marker=MK[l])
    a.plot([],[],'o',mfc='white',mec='0.3',mew=1.5,label='approximate likelihood'); a.plot([],[],'x',c='0.3',mew=2,label=r'signal $N_{\rm eff}<25$'); a.plot([],[],'o',ms=14,mfc='none',mec='#d62728',mew=2,label='selected')
    a.set_xscale('log'); a.set_yscale('log'); b.set_yscale('log'); a.set_xlim(1.3e-2,1.5e-5); a.set_ylabel('J [pb]'); a.set_ylim(.017,.2); a.set_yticks([.02,.03,.05,.1]); a.set_yticklabels(['0.02','0.03','0.05','0.1']); a.yaxis.set_minor_formatter(plt.NullFormatter()); ps.legend(a,'upper right',(.97,.97),fontsize=13); b.set_ylabel('Smallest QCD\n'+r'$N_{\rm eff}$ (any $\alpha$)'); b.set_xlabel(r'$1-P(S)$ threshold'); ps.annotate(a,HL,HR); done(f,'exp_threshold_scan_grid')
def fine():
    f,(a,b)=two((1.6,1),(7.5,8)); D=rd('fine_threshold_scan.csv')
    for l,_ in F5[3:]:
        d=[r for r in D if r['method']==l and r['J_approx_pb'] and float(r['PS_min'])>=.9988]; u=np.array([1-float(r['PS_min']) for r in d]); J=np.array([float(r['J_approx_pb']) for r in d]); e=np.array([int(r['min_signal_Neff'])>=25 for r in d]); g=np.array([r['selected']=='1' for r in d]); o=np.argsort(u); u,J,e,g,N=u[o],J[o],e[o],g[o],np.array([min(float(r[f'QCD_Neff_{c}']) for c in AL) for r in d])[o]
        a.plot(np.where(e,u,np.nan),J,color=COL[l],label=NM[l],marker=MK[l],ms=4); i=np.flatnonzero(e)[0]; a.plot(u[:i+1],J[:i+1],':',color=COL[l]); a.plot(u[g],J[g],'o',ms=15,mfc='none',mec='#d62728',mew=2); b.plot(u,N,color=COL[l])
    a.plot([],[],':',c='0.3',label=r'signal $N_{\rm eff}<25$'); a.plot([],[],'o',ms=13,mfc='none',mec='#d62728',mew=2,ls='',label='selected point')
    a.set_xscale('log'); b.set_yscale('log'); a.set_xlim(1.2e-3,1e-5); a.set_ylim(.01,.045); a.set_ylabel('J [pb]'); ps.legend(a,'upper right',(.97,.97),fontsize=13); b.set_ylabel('Smallest QCD\n'+r'$N_{\rm eff}$ (any $\alpha$)'); b.set_xlabel(r'$1-P(S)$ threshold'); ps.annotate(a,HL,HR); done(f,'pub_fig6_threshold_scan')
def coverage():
    S=rd('qcd_slice_coverage.csv'); 
    for q,n in(('raw_survivors','raw'),('fraction_of_background','fraction')):
        fig,ax=plt.subplots(1,5,figsize=(20,8.5),sharey=True)
        for a,l in zip(ax,LB):
            A=['all']+AL; Z=np.array([[float(next(r for r in S if r['method']==l and r['alpha']==c and r['pthat_slice_GeV']==s)[q]) for c in A] for s in SL]); a.imshow(np.where(Z>0,Z,np.nan),origin='lower',aspect='auto',cmap='Blues',norm=LogNorm(1,1e5) if n=='raw' else Normalize(0,.6))
            for i in range(20):
                for j in range(4): z=Z[i,j]; a.text(j,i,('0' if z==0 else '%d'%z if z<1e4 else '%.0fk'%(z/1e3)) if n=='raw' else ('0' if z==0 else '<.01' if z<.005 else '%.2f'%z),ha='center',va='center',fontsize=11,color='#d62728' if z==0 else 'white' if z>(2e3 if n=='raw' else .35) else 'k',fontweight='bold' if z==0 else None)
            a.set_xticks(range(4)); a.set_xticklabels(['all','.15–.25','.25–.35','.35–.50'],fontsize=12); a.set_yticks(range(20)); a.set_yticklabels(SL,fontsize=12); a.tick_params(which='both',length=0); a.set_title(NM[l],fontsize=13); a.set_xlabel(r'$\alpha$ category',fontsize=15)
        ax[0].set_ylabel(r'$\hat{p}_T$ slice [GeV]'); fig.subplots_adjust(wspace=.04); done(fig,('pub_fig4_slice_coverage' if n=='raw' else 'exp_slice_background_fraction'))
def coverage_mass():
    e=np.array([354,453,565,693,838,1000,1181,1383,1607,1856,2132,2438,2775,3279,4010.]); fig,ax=plt.subplots(1,5,figsize=(22,8),sharey=True)
    for a,(l,k) in zip(ax,F5):
        P=get(k); Z=np.zeros((20,len(e)-1))
        for c in range(3): 
            for f in range(NF[c]): Z[:,np.searchsorted(e,FE[c][f],'right')-1]+=P.q[c][:,f]
        a.imshow(np.where(Z>0,Z,np.nan),origin='lower',aspect='auto',cmap='Blues',norm=LogNorm(1,1e5)); a.contour
        for i in range(20):
            for j in range(Z.shape[1]):
                if Z[i,j]>0 and Z[i,j]<100: a.text(j,i,'%d'%Z[i,j],ha='center',va='center',fontsize=7.5)
        a.set_xticks(np.arange(0,len(e),2)-.5); a.set_xticklabels(['%.1f'%(v/1e3) for v in e[::2]],fontsize=11); a.set_yticks(range(20)); a.set_yticklabels(SL,fontsize=12); a.tick_params(which='both',length=0); a.set_title(NM[l],fontsize=14); a.set_xlabel(r'$m_{2j}$ [TeV]',fontsize=15)
    ax[0].set_ylabel(r'$\hat{p}_T$ slice [GeV]'); fig.subplots_adjust(wspace=.04); done(fig,'exp_slice_coverage_vs_mass')
def frozen():
    f,a=ps.canvas()
    for l in LB: line(a,l,RT.L(l,'nominal')/RT.L(l,'nominal','frozen'))
    a.set_ylabel('Limit, nominal / MC statistics frozen'); xm(a); a.set_ylim(.9,a.get_ylim()[1]*1.3); a.axhline(1,c='k',lw=.8); ps.annotate(a,HL,HR); ps.legend(a,'upper right',(.97,.97),fontsize=14); done(f,'pub_fig5_nominal_over_frozen')
def leave():
    R=[r for r in rd('leave_one_alpha_out.csv') if r['mc_statistics']=='profiled']; Z=np.array([[float(r[f'impact_m{m}']) if r[f'impact_m{m}'] else np.nan for m in M]+[float(r['geometric_mean_impact']) if r['geometric_mean_impact'] else np.nan] for r in R]); f,a=plt.subplots(figsize=(13,9)); a.imshow(np.clip(Z,1e-3,None),aspect='auto',cmap='Oranges',norm=LogNorm(.01,5))
    for i in range(len(R)):
        for j in range(12): z=Z[i,j]; a.text(j,i,'no limit' if np.isnan(z) and j<11 else '–' if np.isnan(z) else '%+.0f%%'%(100*z) if abs(z)>=.0095 else '%+.1f%%'%(100*z),ha='center',va='center',fontsize=11,color='#b00' if np.isnan(z) else 'white' if z>1 else 'k')
    a.set_xticks(range(12)); a.set_xticklabels([str(m) for m in M]+['geom.\nmean'],fontsize=13); a.set_yticks(range(15)); a.set_yticklabels([f"{NM[r['method']]}, "+r'$\alpha$ '+r['removed_alpha'] for r in R],fontsize=12); a.tick_params(which='both',length=0); [a.axhline(i-.5,c='k',lw=1) for i in(3,6,9,12)]; a.axvline(10.5,c='k',lw=1.5); a.set_xlabel(ps.MASS_LABEL['octet']); a.set_title(r'Limit change when one $\alpha$ category is removed',fontsize=16); done(f,'exp_leave_one_alpha_out')
def scenarios():
    keep=lambda n:('statistical error' in n) if n.startswith('95%') else n=='missing slices extrapolated, carried slope, frozen' or not(', frozen' in n or 'free slope' in n or 'statistical error' in n)
    R=[r for r in rd('robustness_summary.csv') if keep(r['scenario'])]; [r.update(scenario=r['scenario'].replace(', with statistical error of the addition','').replace(' where it is empty',', if empty').replace('N_eff >= 4',r'$N_{\rm eff}\geq4$').replace('alpha',r'$\alpha$')) for r in R]; C=[('cms_over_pairwise_assignment','CMS / pairwise,\nassignment only','pairwise',0),('original_over_pairwise_assignment','Original / pairwise,\nassignment only','alt',0),('classification_gain_original','Classification gain,\noriginal','vanilla',1),('classification_gain_pairwise','Classification gain,\npairwise','pairwise',1),('original_over_pairwise_classification','Original / pairwise,\nwith classification','alt',1)]
    f,ax=plt.subplots(1,5,figsize=(20,7.5),sharey=True)
    for a,(n,t,c,g) in zip(ax,C):
        for i,r in enumerate(R[::-1]):
            if r[n]: a.plot(float(r[n]),i,'o',color=ps.PALETTE[c],ms=9)
            else: a.text(.5,i,'not defined',transform=a.get_yaxis_transform(),fontsize=11,ha='center',va='center',color='0.4')
        a.axvline(1,c='k',lw=1); a.axvline(float(R[0][n]),c=ps.PALETTE[c],ls=':',lw=1.2); a.set_title(t,fontsize=15); a.set_xlabel('ratio of J',fontsize=15); u,v=a.get_xlim(); a.set_xlim(min(u,.9),max(v,1.15)); a.tick_params(axis='y',which='minor',length=0)
    ax[0].set_yticks(range(len(R))); ax[0].set_yticklabels([r['scenario'] for r in R[::-1]],fontsize=13); f.subplots_adjust(wspace=.08); done(f,'exp_robustness_of_ratios')
def binning():
    f,a=ps.canvas()
    for l in LB: line(a,l,RT.L(l,'bins_qcd_neff4')/RT.L(l,'nominal'))
    a.axhline(1,c='k',lw=.8); a.set_ylabel(r'Limit, bins with QCD $N_{\rm eff}\geq4$ / nominal'); xm(a); a.set_ylim(.9,a.get_ylim()[1]*1.3); ps.annotate(a,HL,HR); ps.legend(a,'upper right',(.97,.97),fontsize=14); done(f,'exp_alternative_binning')
def fills():
    f,ax=plt.subplots(1,2,figsize=(15,6),sharey=True)
    for a,(v,t) in zip(ax,(('fillsim_carried_slope','slope from looser threshold'),('fillsim_constant','constant retention'))):
        for l in LB: line(a,l,RT.L(l,v if (l,v,'profiled') in RT.V else 'fillsim_carried_slope')/RT.L(l,'nominal'))
        a.axhline(1,c='k',lw=.8); xm(a); ps.annotate(a,HL,HR,['Empty slices extrapolated:',t]); 
    ax[0].set_ylabel('Limit with added QCD / nominal'); ax[0].set_ylim(.9,2.6); ps.legend(ax[1],'upper right',(.97,.84),fontsize=13); f.subplots_adjust(wspace=.05); done(f,'exp_missing_slices')
def pairing():
    R=rd('low_mass_pairing.csv'); f,ax=plt.subplots(1,2,figsize=(15,6.2),sharey=True)
    for a,l,t in((ax[0],LB[3],'Original'),(ax[1],LB[4],'Pairwise')):
        g=lambda l,c:[float(r[c]) if r[c] else np.nan for r in R if r['method']==l]; c=COL[l]; a.plot(X,g(LB[LB.index(l)-2],'selected_purity'),'--',marker=MK[l],mfc='white',mec=c,mew=1.5,color=c,label='assignment-only selection'); a.plot(X,g(l,'no_PS_cut_purity'),':',marker='v',color='0.45',label='classification selection, no $P(S)$ cut'); a.plot(X,g(l,'selected_purity'),'-',marker=MK[l],color=c,label='classification selection'); xm(a); a.set_ylim(0,1.25); ps.annotate(a,HL,HR,[t]); ps.legend(a,'upper right',(.97,.97),fontsize=13)
    ax[0].set_ylabel('Fraction with correct pairing'); f.subplots_adjust(wspace=.05); done(f,'pub_fig7_pairing_purity')
    H=rd('mass_shape_correct_wrong.csv'); f,ax=plt.subplots(4,4,figsize=(20,17),sharex=True)
    for i,l in enumerate(LB[1:]):
        for j,m in enumerate((500,600,700,1000)):
            a=ax[i,j]; d=[r for r in H if r['method']==l and int(r['mass_GeV'])==m]; lo=np.array([float(r['m2j_over_M_lo']) for r in d])[::2]; u=np.array([int(r['correct']) for r in d]).reshape(-1,2).sum(1); w=np.array([int(r['wrong']) for r in d]).reshape(-1,2).sum(1); a.bar(lo,u,.1,align='edge',color=COL[l],label=f'correct ({u.sum()})'); a.bar(lo,w,.1,bottom=u,align='edge',color='0.75',label=f'incorrect ({w.sum()})'); a.axvspan(.85,1.15,color='#d62728',alpha=.08,lw=0); a.set_xlim(.4,3.6); a.set_ylim(0,max((u+w).max()*1.45,3)); ps.legend(a,'upper right',(.97,.95),fontsize=14); a.text(.97,.68,f'$M_S$ = {m} GeV',transform=a.transAxes,ha='right',fontsize=14)
            if i==3: a.set_xlabel(r'$m_{2j}/M_S$')
            if j==0: a.set_ylabel(NM[l].replace(', ','\n')+'\nsimulated events',fontsize=15)
    f.subplots_adjust(hspace=.06,wspace=.2); done(f,'exp_low_mass_shapes')
if __name__=='__main__':
    for n in sys.argv[1:] or ['limits','arch','gain','landscapes','threshold','fine','coverage','coverage_mass','frozen','leave','scenarios','binning','fills','pairing']: globals()[n]()
