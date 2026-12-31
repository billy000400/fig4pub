from pairing import *; from publication_style import *; import matplotlib.pyplot as plt; from matplotlib.lines import Line2D
use_style(); plt.rcParams.update({'font.size':14,'axes.labelsize':16,'xtick.labelsize':13,'ytick.labelsize':13,'legend.fontsize':11.5}); NM={O:'Original attention',PW:'Pairwise attention'}; CO={O:PALETTE['vanilla'],PW:PALETTE['pairwise']}; MK={O:'o',PW:'s'}
def out(fig,n): fig.tight_layout(); fig.savefig(FIG/(n+'.pdf')); fig.savefig(FIG/(n+'.png'),dpi=120); plt.close(fig); print(n)
rd=lambda f:list(csv.DictReader(open(OUT/f))); F=lambda x:float(x) if x not in('','None') else np.nan
# 12 prescriptions
R=[r for r in rd('prescription_comparison.csv') if r['branch']=='classification']; T=[5,10,12,15,20,25,30,45]
fig,ax=plt.subplots(1,2,figsize=(16,6.5)); ST={'A':('-','per category, all kept'),'B':('--','per category, others dropped'),'E':(':','all categories together')}
for p,(ls,t) in ST.items():
    g=lambda a,c:[F(next(r for r in R if r['prescription']==p and r['architecture']==a and r['parameter']==str(x))[c]) for x in T]
    for a in ARCH: ax[0].plot(T,g(a,'J_pb'),color=CO[a],ls=ls,marker=MK[a],ms=6,lw=2)
    ax[1].plot(T,g(O,'ratio_original_over_pairwise'),color='k',ls=ls,marker='o',ms=6,lw=2,label=t)
ax[0].set_ylabel('Best $J$ [pb]'); ax[0].set_yscale('log'); ax[0].set_ylim(.018,.12); ax[0].legend(handles=[Line2D([],[],color=CO[a],marker=MK[a],lw=2,label=NM[a]) for a in ARCH]+[Line2D([],[],color='k',ls=l,lw=2,label=t) for l,t in ST.values()],frameon=False,loc='upper left')
ax[1].axhline(1,color='#888',lw=1); ax[1].set_ylabel('$J$ original / $J$ pairwise'); ax[1].set_ylim(.4,1.6); ax[1].legend(frameon=False,loc='upper right',title='Required QCD $N_{eff}$ applied to')
for x in ax: x.set_xlabel(r'Required QCD $N_{eff}$'); x.set_xlim(0,48)
out(fig,'fig12_prescriptions')
# 13 leave one category out
L=rd('leave_one_category_out.csv'); X=[(PW,'3.5','0.5','0.9995'),(PW,'3.5','0.3','0.998'),(O,'3.0','0.3','0.99995'),(O,'3.0','none','0.9999')]; fig,ax=plt.subplots(1,4,figsize=(22,5.8),sharey=True)
for x,(a,d,p,s) in zip(ax,X):
    for al,c,mk in zip(AL,('#d95f02','#7570b3','#1b9e77'),'os^'):
        v=[r for r in L if r['architecture']==a and F(r['dR_max'])==float(d) and r['DP_min']==p and F(r['PS_min'])==float(s) and r['removed_alpha']==al]; assert len(v)==11; x.plot(M,[1+F(r['I_c']) for r in v],color=c,marker=mk,lw=1.8,label=rf"without $\alpha$ {al} ($N_{{eff}}$ {F(v[0]['QCD_Neff_removed']):.1f})")
    x.axhline(1,color='#888',lw=1); x.set_yscale('log'); x.set_ylim(.9,40); x.set_xlabel('Octet mass [GeV]'); x.set_title(f'{NM[a]}, {float(d):g}/{p}/{s}',fontsize=13); x.legend(frameon=False,loc='upper right')
ax[0].set_ylabel('Limit without category / full limit'); out(fig,'fig13_leave_one_category_out')
# 14 MC statistics
D=rd('mc_statistics_decomposition.csv'); fig,ax=plt.subplots(figsize=(14,6.5)); C=[('J_all_MC_stat_frozen','all MC statistical nuisances off','#9ecae1','v'),('J_QCD_MC_stat_negligible','QCD off','#3182bd','s'),('J_signal_MC_stat_off','signal off','#e6550d','^'),('J_nominal','nominal','k','o')]
for i,r in enumerate(D): ax.plot([i,i],[F(r['J_all_MC_stat_frozen']),F(r['J_nominal'])],color='#bbb',lw=2,zorder=0)
for c,t,k,mk in C: ax.plot(range(len(D)),[F(r[c]) for r in D],ls='',marker=mk,color=k,ms=8,label=t)
ax.set_yscale('log'); ax.set_ylim(.012,.3); ax.set_ylabel('$J$ [pb]'); ax.set_xticks(range(len(D))); ax.minorticks_off(); ax.set_xticklabels([('orig. ' if r['architecture']==O else 'pair. ')+'/'.join(f'{F(r[k]):g}' if r[k]!='none' else 'none' for k in('dR_max','DP_min','PS_min')) for r in D],rotation=35,ha='right',fontsize=11); ax.legend(frameon=False,ncol=4,loc='upper center'); out(fig,'fig14_mc_statistics_decomposition')
# 15 pairing
W=rd('signal_pairing_by_mass.csv'); SS=rd('sensitivity_by_pairing_and_peak.csv'); fig,ax=plt.subplots(2,3,figsize=(20,12)); ax=ax.ravel(); SG=[('preselected',':','no selection'),('signal+QCD point without classifier','--',r'$\Delta R$ and DP only'),('signal+QCD point','-',r'$\Delta R$, DP and $P(S)$')]
for i,(k,y) in enumerate((('efficiency_fit_range','Selected signal in fit range / generated'),('correct_given_reconstructible','Correct pairing, given reconstructible'),('purity_in_fit_range','Correct-pair fraction in fit range'),('fraction_within_15pct',r'Fraction with $|\overline{m}_{2j}/M-1|<0.15$'))):
    for a in ARCH:
        for st,ls,t in SG: ax[i].plot(M,[F(r[k]) for r in W if r['stage']==st and r['architecture']==a],color=CO[a],ls=ls,marker=MK[a],ms=5,lw=2)
    ax[i].set_ylabel(y); ax[i].set_ylim(0,{0:1.3,1:.8,2:.42,3:1.05}[i])
ax[0].legend(handles=[Line2D([],[],color=CO[a],marker=MK[a],lw=2,label=NM[a]) for a in ARCH]+[Line2D([],[],color='#444',ls=l,lw=2,label=t) for _,l,t in SG],frameon=False,ncol=2)
for a in ARCH:
    v=[r for r in W if r['stage']=='signal+QCD point without classifier' and r['architecture']==a]; ax[4].plot(M,[F(r['correct_lost_below_threshold'])/F(r['correct_in_alpha_range']) for r in v],color=CO[a],marker=MK[a],lw=2,label=NM[a]+', correct'); ax[4].plot(M,[F(r['wrong_lost_below_threshold'])/(F(r['selected_in_alpha_range'])-F(r['correct_in_alpha_range'])) for r in v],color=CO[a],marker=MK[a],ls=':',lw=2,label=NM[a]+', wrong')
    v=[r for r in SS if r['criterion']=='signal+QCD' and r['architecture']==a and r['PS_min']!='none']; ax[5].plot(M,[F(r['limit_ratio_to_all: wrong pairs only']) for r in v],color=CO[a],marker=MK[a],ls=':',lw=2,label=NM[a]+', wrong pairs only'); ax[5].plot(M,[F(r['limit_ratio_to_all: correct pairs only']) for r in v],color=CO[a],marker=MK[a],lw=2,label=NM[a]+', correct pairs only')
ax[4].set_ylabel('Fraction below the mass threshold'); ax[4].set_ylim(0,1.1); ax[4].legend(frameon=False); ax[5].set_yscale('log'); ax[5].set_ylim(.8,300); ax[5].axhline(1,color='#888',lw=1); ax[5].set_ylabel('Limit / limit with all pairs'); ax[5].legend(frameon=False)
for x in ax: x.set_xlabel('Octet mass [GeV]')
out(fig,'fig15_pairing_and_sensitivity')
# 16 m2j and score by pairing
fig,ax=plt.subplots(2,3,figsize=(20,12)); K={True:'-',False:'--'}
for i,m in enumerate((500,700,1000)):
    j=M.index(m)
    for a in ARCH:
        e=EV[a]; p=JOINT[1,a]; s=cutmask(e,p[:2]+(0.,))&(e['j']==j)&(e['al']>.15)&(e['al']<.5); q=cutmask(e,p)&s
        for c in(True,False):
            z=s&(e['cor']==c); ax[0,i].hist(e['m'][z]/m,bins=np.arange(0,2.51,.05),histtype='step',color=CO[a],ls=K[c],lw=2,weights=np.full(z.sum(),1/s.sum())); ax[1,i].hist(np.clip(-np.log10(np.maximum(1-e['p'][z].astype(float),1e-7)),0,6.45),bins=np.arange(0,6.51,.25),histtype='step',color=CO[a],ls=K[c],lw=2,density=True)
    ax[0,i].set_xlabel(r'$\overline{m}_{2j}/M$'); ax[0,i].set_ylabel('Fraction of selected / 0.05'); ax[1,i].set_xlabel(r'$-\log_{10}(1-P(S))$, last bin includes overflow'); ax[1,i].set_ylabel('Normalised to unity')
    for r in(0,1): ax[r,i].text(.04,.94,f'M = {m} GeV, no $P(S)$ cut',transform=ax[r,i].transAxes,va='top'); ax[r,i].set_ylim(0,ax[r,i].get_ylim()[1]*1.45)
    ax[0,i].axvline(FE[2][0]/m,color='#888',lw=1,ls=':')
    ax[1,i].legend(handles=[Line2D([],[],color=CO[a],lw=2,label=NM[a]) for a in ARCH]+[Line2D([],[],color='#444',ls=l,lw=2,label=t) for l,t in(('-','correct pairs'),('--','wrong pairs'))],frameon=False,loc='upper right')
out(fig,'fig16_mass_and_score_by_pairing')
# 17 slice depletion
fig,ax=plt.subplots(2,2,figsize=(17,11)); ax=ax.ravel(); from qcd_extrapolation import filled
for x,k in zip(ax,((PW,(3.5,.5,.9995)),(PW,(3.5,.3,.998)),(O,(3.,.3,.99995)),(O,(3.,0.,.9999)))):
    P=pt(k); Fk=filled(k); u=np.arange(20)
    for c,(cc,mk) in enumerate(zip(('#d95f02','#7570b3','#1b9e77'),'os^')):
        n=P.q[c].sum(1); y=n*WQ; x.errorbar(u[n>0]+.12*(c-1),y[n>0],np.minimum(np.sqrt(n[n>0])*WQ[n>0],.95*y[n>0]),ls='',marker=mk,color=cc,ms=7,label=rf'$\alpha$ {AL[c]}'); f=WQ*Fk[:,c].sum(1); x.plot(u,np.where(f>0,f,np.nan),color=cc,lw=1.5,ls=':')
    x.set_yscale('log'); x.set_ylim(1e-3,1e5); x.set_xlim(1.5,19.5); x.set_xticks(u[2:]); x.set_xticklabels([s.split('-')[0] for s in SL[2:]],rotation=60,fontsize=11); x.minorticks_off(); x.set_xlabel(r'Lower edge of generated $\hat p_T$ slice [GeV]'); x.set_ylabel(r'QCD yield in 355 fb$^{-1}$'); x.set_title(f'{NM[k[0]]}, {name(k[1])}',fontsize=13); x.legend(frameon=False,title='points: simulation; dotted: extrapolation in $P(S)$')
out(fig,'fig17_pthat_slice_coverage')
