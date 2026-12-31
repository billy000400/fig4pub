"""Final templates per alpha category: raw QCD events by pThat slice, weighted yields with MC uncertainty and signal, N_eff per bin."""
from common import *; from publication_style import *; import matplotlib.pyplot as plt; from concurrent.futures import ProcessPoolExecutor; import multiprocessing as mp
use_style(); plt.rcParams.update({'font.size':13,'axes.labelsize':15,'xtick.labelsize':12,'ytick.labelsize':12}); NM={O:'original',PW:'pairwise'}
SM=(500,600,700,1000,1500); SC_=['#c51b7d','#e08214','#d9b400','#1b7837','#2166ac']; GR=[(0,4),(4,5),(5,6),(6,7),(7,8),(8,10),(10,13),(13,20)]
lab=lambda a,b:(SL[a].split('-')[0]+'-'+SL[b-1].split('-')[1]).replace('-inf','+')
def draw(job):
    tag,title,E,NS,SY=job; cm=plt.cm.cividis; fig,ax=plt.subplots(3,3,figsize=(19,14),gridspec_kw=dict(height_ratios=[1,1.35,.75]))
    for c in range(3):
        e=np.array([E[c][0][0]]+[h for l,h in E[c]],float); w=e[1:]-e[:-1]; n=NS[c]; y=n*WQ[:,None]
        for r,Z in((0,n),(1,y)):
            base=np.zeros(len(w))
            for i,(x,z) in enumerate(GR):
                t=Z[x:z].sum(0); ax[r,c].bar(e[:-1],t,w,bottom=base,align='edge',color=cm(i/7.),label=lab(x,z),lw=0); base=base+t
            ax[r,c].stairs(base,e,color='k',lw=1)
        B=y.sum(0); V=(n*WQ[:,None]**2).sum(0); er=np.sqrt(V); ax[1,c].bar(e[:-1],2*er,w,bottom=B-er,align='edge',fill=False,hatch='////',ec='#777',lw=0,label='QCD MC stat. unc.')
        for m,k in zip(SM,SC_): ax[1,c].stairs(np.where(SY[m][c]>0,SY[m][c],np.nan),e,color=k,lw=2.2,label=f'signal {m} GeV')
        ax[2,c].stairs(B*B/V,e,color='k',lw=1.6); ax[2,c].axhline(10,color='#d62728',lw=1,ls='--'); ax[2,c].text(.98,.05,f'category $N_{{eff}}$ = {B.sum()**2/V.sum():.1f}, raw = {int(n.sum())}',transform=ax[2,c].transAxes,ha='right')
        ax[0,c].set_yscale('log'); ax[1,c].set_yscale('log'); ax[2,c].set_yscale('log'); ax[0,c].set_ylim(.6,n.sum(0).max()*300); ax[1,c].set_ylim(min(B.min(),1)*.2,B.max()*3e3); ax[2,c].set_ylim(.5,max((B*B/V).max()*3,30))
        for r in(0,1,2): ax[r,c].set_xlim(e[0],e[-1])
        ax[0,c].text(.04,.93,rf'$\alpha$ {AL[c]}',transform=ax[0,c].transAxes,va='top'); ax[2,c].set_xlabel(r'$\overline{m}_{2j}$ [GeV]')
        for i in np.flatnonzero(n.sum(0)<5): ax[0,c].text((e[i]+e[i+1])/2,n[:,i].sum()*1.3,int(n[:,i].sum()),ha='center',fontsize=11)
    ax[0,0].set_ylabel('Raw QCD events / bin'); ax[1,0].set_ylabel(r'Events in 355 fb$^{-1}$ / bin'); ax[2,0].set_ylabel(r'QCD $N_{eff}$ / bin')
    ax[0,2].legend(ncol=2,frameon=False,fontsize=10.5,loc='upper right',title=r'QCD, generated $\hat p_T$ [GeV]',title_fontsize=11); h,l=ax[1,1].get_legend_handles_labels(); I=[i for i,t in enumerate(l) if t.startswith(('signal','QCD MC'))]; ax[1,1].legend([h[i] for i in I],[l[i] for i in I],ncol=2,frameon=False,fontsize=11,loc='upper right')
    fig.suptitle(title,fontsize=15,y=.995); fig.tight_layout(rect=(0,0,1,.985)); fig.savefig(FIG/(tag+'.pdf')); fig.savefig(FIG/(tag+'.png'),dpi=100); plt.close(fig); return tag
def sel(P): return [P.edges(c) for c in range(3)],[np.stack([P.q[c][:,x:y].sum(1) for x,y in P.g[c]],1) if P.q[c].shape[1]!=len(P.g[c]) else P.q[c] for c in range(3)],{m:[P.s[c][M.index(m)]*1. for c in range(3)] for m in SM}
if __name__=='__main__':
    J=[]
    for br in(0,1):
        for a in ARCH:
            for R,t in((SIGONLY,'signal-only criterion'),(JOINT,'signal+QCD criterion')):
                P=pt((a,R[br,a])); E,N,S=sel(P); S={m:[P.sr[c][M.index(m)]*WS[m] for c in range(3)] for m in SM}; assert all(abs((N[c]*WQ[:,None]).sum(0)/P.b[c]-1).max()<1e-9 for c in range(3))
                J.append((f"fig10_templates_{'cls' if br else 'assign'}_{NM[a]}_{'signal' if R is SIGONLY else 'signal_qcd'}",f'{NM[a].capitalize()} attention, {name(R[br,a])} (max. $\\Delta R$ / min. DP'+(' / min. $P(S)$' if br else '')+f'), optimum of the {t}',E,N,S))
    import cms_bins as C; J.append(('fig10_templates_cms_baseline','CMS geometric pairing (baseline)',[[(FE[c][x],FE[c][y]) for x,y in C.G[c]] for c in range(3)],[np.stack([C.q[:,c,x:y].sum(1) for x,y in C.G[c]],1) for c in range(3)],{m:[C.arr(c,f'sig_m{m}',1) for c in range(3)] for m in SM}))
    mp.set_start_method('fork')
    with ProcessPoolExecutor(5) as ex: print(*ex.map(draw,J),sep='\n')
