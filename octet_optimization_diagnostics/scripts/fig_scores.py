from score_analysis import *; from publication_style import *; import matplotlib.pyplot as plt; from matplotlib.lines import Line2D
import publication_style as PS; use_style(); plt.rcParams.update({'font.size':15,'axes.labelsize':17,'xtick.labelsize':14,'ytick.labelsize':14,'legend.fontsize':12})
CO={O:PALETTE['vanilla'],PW:PALETTE['pairwise']}; NM={O:'Original attention',PW:'Pairwise attention'}
def out(fig,n): fig.tight_layout(); fig.savefig(FIG/(n+'.pdf')); fig.savefig(FIG/(n+'.png'),dpi=130); plt.close(fig); print(n)
def tag(ax,s,loc=(.03,.95),va='top'): ax.text(*loc,s,transform=ax.transAxes,fontsize=12.5,va=va)
TT=np.r_[np.arange(0,10.05,.1)]; tl=np.log10(1+np.exp(LG[:-1]+.01))
def inT(h): return np.stack([np.histogram(tl,TT,weights=x)[0] for x in np.atleast_2d(h)])
if __name__=='__main__':
    ST=[('presel','Common preselection'),('common',r'Same cuts: $\Delta R<3.0$, DP $>0.3$'),('own','Own optimised $\\Delta R$, DP')]
    # 1 linear
    fig,ax=plt.subplots(2,3,figsize=(19,11))
    for i,(st,t) in enumerate(ST):
        for a in ARCH:
            Q=H[f'{a}|qcd|{st}|linear'].astype(float); S=H[f'{a}|sig|{st}|linear'].astype(float); x=np.linspace(0,1,201); w=WQ@Q; sg=(S/S.sum(1,keepdims=True)).mean(0)
            ax[0,i].stairs(w/w.sum()*200,x,color=CO[a],lw=2,ls='--'); ax[0,i].stairs(sg*200,x,color=CO[a],lw=2); ax[1,i].stairs(Q.sum(0),x,color=CO[a],lw=2,ls='--'); ax[1,i].stairs(S.sum(0),x,color=CO[a],lw=2)
        for r in(0,1): ax[r,i].set_yscale('log'); ax[r,i].set_xlabel('$P(S)$'); ax[r,i].set_xlim(0,1)
        ax[0,i].set_ylabel('Normalised to unity (weighted)'); ax[1,i].set_ylabel('Raw simulated events / 0.005'); lo,hi=ax[0,i].get_ylim(); ax[0,i].set_ylim(lo,hi*30); lo,hi=ax[1,i].get_ylim(); ax[1,i].set_ylim(lo,hi*30); tag(ax[0,i],t); tag(ax[1,i],t)
        L=[Line2D([],[],color=CO[a],lw=2) for a in ARCH]+[Line2D([],[],color='#444',lw=2),Line2D([],[],color='#444',lw=2,ls='--')]; ax[0,i].legend(L,[NM[a] for a in ARCH]+['Signal, equal mass weights','QCD'],loc='upper right',frameon=False,bbox_to_anchor=(1,.93))
    out(fig,'fig01_score_linear')
    # 2 tail
    fig,ax=plt.subplots(2,3,figsize=(19,11))
    for i,(st,t) in enumerate(ST):
        for a in ARCH:
            Q,S=ql(a,st),sl(a,st); q,s=inT(WQ@Q)[0],inT((S/S.sum(1,keepdims=True)).mean(0))[0]; ax[0,i].stairs(np.where(q>0,q/q.sum(),np.nan),TT,color=CO[a],lw=2,ls='--'); ax[0,i].stairs(np.where(s>0,s/s.sum(),np.nan),TT,color=CO[a],lw=2)
            ax[1,i].stairs(inT(Q.sum(0))[0],TT,color=CO[a],lw=2,ls='--'); ax[1,i].stairs(inT(S.sum(0))[0],TT,color=CO[a],lw=2)
        for r in(0,1): 
            ax[r,i].set_yscale('log'); ax[r,i].set_xlabel(r'$-\log_{10}(1-P(S))$'); ax[r,i].set_xlim(0,8); lo,hi=ax[r,i].get_ylim(); ax[r,i].set_ylim(max(lo,1e-9 if r==0 else .5),hi*40); tag(ax[r,i],t); [ax[r,i].axvline(-math.log10(1-x),color='#aaa',lw=.8,ls=':') for x in(.95,.99,.999,.9999)]
        ax[0,i].set_ylabel('Fraction per 0.1 (weighted)'); ax[1,i].set_ylabel('Raw simulated events / 0.1')
        ax[0,i].legend(L,[NM[a] for a in ARCH]+['Signal, equal mass weights','QCD'],loc='upper right',frameon=False,bbox_to_anchor=(1,.93))
    out(fig,'fig02_score_tail')
    # 3 mass, 4 slices
    cm=plt.cm.viridis; fig,ax=plt.subplots(1,2,figsize=(15,6.5),sharey=True)
    for x,a in zip(ax,ARCH):
        for j,m in enumerate(M): h=inT(sl(a,'presel')[j])[0]; x.stairs(np.where(h>0,h/h.sum(),np.nan),TT,color=cm(j/11),lw=1.6,label=f'{m} GeV')
        x.set_yscale('log'); x.set_xlim(0,8); x.set_ylim(1e-5,20); x.set_xlabel(r'$-\log_{10}(1-P(S))$'); tag(x,NM[a]+', common preselection'); x.legend(ncol=3,loc='upper right',frameon=False,bbox_to_anchor=(1,.92),fontsize=11)
    ax[0].set_ylabel('Fraction of signal per 0.1'); out(fig,'fig03_score_signal_by_mass')
    fig,ax=plt.subplots(2,2,figsize=(16,12))
    for i,a in enumerate(ARCH):
        for j in range(2,20):
            h=inT(ql(a,'common_fit')[j])[0]; c=plt.cm.plasma((j-2)/19); ax[0,i].stairs(np.where(h>0,h,np.nan),TT,color=c,lw=1.5,label=SL[j]); ax[1,i].stairs(np.where(h>0,h*WQ[j],np.nan),TT,color=c,lw=1.5)
        for r in(0,1): ax[r,i].set_yscale('log'); ax[r,i].set_xlim(0,8); ax[r,i].set_xlabel(r'$-\log_{10}(1-P(S))$'); tag(ax[r,i],NM[a]+r', $\Delta R<3.0$, DP $>0.3$, fit range')
        ax[0,i].set_ylim(.7,3e7); ax[1,i].set_ylim(1e-4,1e9); ax[0,i].legend(ncol=5,fontsize=10,frameon=False,loc='upper right',bbox_to_anchor=(1,.93),title=r'Generated $\hat p_T$ [GeV]',title_fontsize=11); ax[0,i].set_ylabel('Raw QCD events / 0.1'); ax[1,i].set_ylabel(r'QCD events in 355 fb$^{-1}$ / 0.1')
    out(fig,'fig04_score_qcd_by_pthat')
    # 5 cumulative, 6 ROC, 7 matched
    ta=np.log10(1+np.exp(LG[:-1])); fig,ax=plt.subplots(1,2,figsize=(15,6.5))
    for x,(st,t) in zip(ax,(('presel','Common preselection'),('common_fit',r'$\Delta R<3.0$, DP $>0.3$, fit range'))):
        for a in ARCH:
            q=tail(WQ@ql(a,st)); S=tail(sl(a,st)); s=(S/S[:,:1]).mean(0); x.plot(ta,np.where(q>0,q/q[0],np.nan),color=CO[a],ls='--',lw=2); x.plot(ta,np.where(s>0,s,np.nan),color=CO[a],lw=2)
        x.set_yscale('log'); x.set_xlim(0,8); x.set_ylim(1e-9,30); x.set_xlabel(r'Threshold, $-\log_{10}(1-P(S)_{\min})$'); x.set_ylabel('Efficiency within the stage'); tag(x,t); x.legend(L,[NM[a] for a in ARCH]+['Signal, equal mass weights','QCD'],loc='lower left',frameon=False)
    out(fig,'fig05_cumulative_efficiency')
    fig,ax=plt.subplots(1,2,figsize=(15,6.5))
    for x,(st,t) in zip(ax,(('presel','Common preselection'),('common_fit',r'$\Delta R<3.0$, DP $>0.3$, fit range'))):
        for a in ARCH:
            q=tail(WQ@ql(a,st)); n=tail(ql(a,st).sum(0)); S=tail(sl(a,st)); k=n>=10
            for j,ls,lw in((None,'-',2.6),(0,':',1.8),(5,'--',1.8),(10,'-.',1.8)):
                s=(S/S[:,:1]).mean(0) if j is None else S[j]/S[j,0]; x.plot(s[k],q[0]/q[k],color=CO[a],ls=ls,lw=lw)
        x.set_yscale('log'); x.set_xscale('log'); x.set_xlim(1e-2,1); x.set_ylim(1,1e8); x.set_xlabel('Signal efficiency within the stage'); x.set_ylabel('QCD rejection (weighted)'); tag(x,t+'\ncurves stop at 10 raw QCD events'); h=[Line2D([],[],color=CO[a],lw=2.6) for a in ARCH]+[Line2D([],[],color="#444",ls=l,lw=1.8) for l in('-',':','--','-.')]; x.legend(h,[NM[a] for a in ARCH]+['equal-mass mixture','500 GeV','1000 GeV','1500 GeV'],loc='upper right',frameon=False)
    out(fig,'fig06_roc')
    mt=list(csv.DictReader(open(OUT/'matched_background_comparison.csv'))); fig,ax=plt.subplots(1,3,figsize=(21,6.3)); B=[float(r['matched_qcd_yield']) for r in mt]
    for a in ARCH: ax[0].plot(B,[float(r[f'{a}_1_minus_P']) for r in mt],color=CO[a],marker='o' if a==O else 's',label=NM[a]); ax[2].plot(B,[float(r[f'{a}_qcd_Neff']) for r in mt],color=CO[a],marker='o' if a==O else 's',label=NM[a])
    for j,m in enumerate(M): ax[1].plot(B,[float(r[f'original_signal_events_{m}'])/float(r[f'pairwise_signal_events_{m}']) for r in mt],color=cm(j/11),label=f'{m}')
    for x in ax: x.set_xscale('log'); x.set_xlabel('Matched QCD yield in fit range'); x.minorticks_on()
    ax[0].set_yscale('log'); ax[0].set_ylabel(r'$1-P(S)$ threshold needed'); ax[0].legend(frameon=False); ax[1].axhline(1,color='#666',lw=1); ax[1].set_ylabel('Signal yield, original / pairwise'); ax[1].legend(ncol=3,frameon=False,title='Mass [GeV]',fontsize=11); ax[2].set_yscale('log'); ax[2].set_ylabel(r'QCD $N_{eff}$, all categories'); ax[2].legend(frameon=False); ax[1].set_ylim(.4,2.4); out(fig,'fig07_matched_background')
