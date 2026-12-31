from common import *; from publication_style import *; import matplotlib.pyplot as plt; from matplotlib.colors import LogNorm; from matplotlib.patches import Patch,Rectangle; from matplotlib.lines import Line2D
use_style(); plt.rcParams.update({'font.size':13,'axes.labelsize':15,'xtick.labelsize':11,'ytick.labelsize':12,'legend.fontsize':12}); NM={O:'Original attention',PW:'Pairwise attention'}; CO={O:PALETTE['vanilla'],PW:PALETTE['pairwise']}
def out(fig,n,tight=True):
    if tight: fig.tight_layout()
    fig.savefig(FIG/(n+'.pdf'),bbox_inches='tight'); fig.savefig(FIG/(n+'.png'),dpi=125,bbox_inches='tight'); plt.close(fig); print(n)
AXS={0:([1.2,1.4,1.6,1.8,2.,2.2,2.5,3.],[0.,.3,.5,.6,.7,.8],[0.]),1:([1.6,1.8,2.,2.2,2.5,3.,3.5,INF],[0.,.3,.5,.6,.7,.8],[.9,.95,.98,.99,.995,.998,.999,.9995,.9998,.9999,.99995,.99998])}
LB=[r'Max. $\Delta R$','Min. DP','Min. $P(S)$']; fm=lambda i,v:('none' if (i==0 and math.isinf(v)) or (i==1 and v==0) else f'{v:g}')
def cell(a,br,x,vx,y,vy,s,b):
    K=[k for k in pts(br,a) if k[1][x]==vx and k[1][y]==vy]
    if not K: return 'untested',None
    P=[pt(k) for k in K]; e=[p for p in P if p.valid and p.minsig>=max(s,1) and p.minneff>=b and np.isfinite(p.J)]
    if e: q=min(e,key=lambda p:p.J); return ('combine' if q.Jc else 'approx'),q
    if all(not p.valid for p in P): return 'empty',None
    return 'ineligible',None
def heat(ax,a,br,x,y,s,b,norm):
    X,Y=AXS[br][x],AXS[br][y]; Z=np.full((len(Y),len(X)),np.nan); best=None
    for i,vy in enumerate(Y):
        for j,vx in enumerate(X):
            st,q=cell(a,br,x,vx,y,vy,s,b); r=lambda **k:ax.add_patch(Rectangle((j-.5,i-.5),1,1,**k))
            if st=='untested': r(fc='white',ec='#bbb',hatch='///',lw=0)
            elif st=='empty': r(fc='#444',ec='none')
            elif st=='ineligible': r(fc='#cfcfcf',ec='none')
            else:
                Z[i,j]=q.J; best=min(best,(q.J,j,i)) if best else (q.J,j,i); rgb=plt.cm.viridis(norm(q.J)); ax.text(j,i,f'{q.J:.3f}',ha='center',va='center',fontsize=8.3,color='white' if sum(rgb[:3])<1.5 else 'black',style='normal' if st=='combine' else 'italic',weight='bold' if st=='combine' else 'normal')
    im=ax.imshow(Z,norm=norm,cmap='viridis',aspect='auto',origin='lower'); 
    if best: ax.add_patch(Rectangle((best[1]-.5,best[2]-.5),1,1,fill=False,ec='#d62728',lw=2.8))
    ax.set_xticks(range(len(X))); ax.set_xticklabels([fm(x,v) for v in X],rotation=45 if x==2 else 0); ax.set_yticks(range(len(Y))); ax.set_yticklabels([fm(y,v) for v in Y]); ax.minorticks_off(); ax.tick_params(length=0,which='both'); ax.set_xlabel(LB[x]); ax.set_ylabel(LB[y]); return im
RQ=[(0,0,'none','No additional statistical requirement'),(25,0,'signal25',r'Signal $N_{eff}\geq25$ at every mass'),(25,25,'signal25_qcd25',r'Signal $N_{eff}\geq25$ and QCD $N_{eff}\geq25$ in every $\alpha$ category')]
LG_=[Patch(fc='white',ec='#999',hatch='///',label='not tested'),Patch(fc='#cfcfcf',label='tested, statistically ineligible'),Patch(fc='#444',label=r'empty QCD template in an $\alpha$ category'),Line2D([],[],ls='',marker='$0.0$',color='k',ms=22,label='bold: Combine; italic: approximate likelihood'),Patch(fc='none',ec='#d62728',lw=2.5,label='minimum')]
if __name__=='__main__':
    n=LogNorm(.016,.4)
    for s,b,f,t in RQ:
        fig,ax=plt.subplots(3,2,figsize=(17,18))
        for c,a in enumerate(ARCH):
            for r,(x,y) in enumerate(((2,0),(2,1),(0,1))): im=heat(ax[r,c],a,1,x,y,s,b,n); ax[r,c].set_title(f'{NM[a]}, best over {LB[3-x-y]}',fontsize=13)
        fig.suptitle('With event classification: geometric-mean expected limit $J$ [pb]. '+t,fontsize=15,y=.995); fig.tight_layout(rect=(0,.03,.93,.985)); cb=fig.add_axes((.945,.25,.014,.5)); cx=fig.colorbar(im,cax=cb,label='$J$ [pb]'); cx.set_ticks([v for v in (.02,.03,.05,.1,.2,.4) if n.vmin<=v<=n.vmax]); cx.ax.set_yticklabels([f'{v:g}' for v in (.02,.03,.05,.1,.2,.4) if n.vmin<=v<=n.vmax]); fig.legend(handles=LG_,loc='lower center',ncol=5,frameon=False,fontsize=11.5); out(fig,f'fig08_heatmap_classification_{f}',False)
    fig,ax=plt.subplots(3,2,figsize=(15,15)); n=LogNorm(.07,.6)
    for r,(s,b,f,t) in enumerate(RQ):
        for c,a in enumerate(ARCH): im=heat(ax[r,c],a,0,0,1,s,b,n); ax[r,c].set_title(f'{NM[a]}\n{t}',fontsize=11.5)
    fig.suptitle('Assignment only: geometric-mean expected limit $J$ [pb]',fontsize=15,y=.995); fig.tight_layout(rect=(0,.03,.92,.985)); cb=fig.add_axes((.94,.25,.015,.5)); cx=fig.colorbar(im,cax=cb,label='$J$ [pb]'); cx.set_ticks([v for v in (.02,.03,.05,.1,.2,.4) if n.vmin<=v<=n.vmax]); cx.ax.set_yticklabels([f'{v:g}' for v in (.02,.03,.05,.1,.2,.4) if n.vmin<=v<=n.vmax]); fig.legend(handles=LG_,loc='lower center',ncol=3,frameon=False,fontsize=11.5); out(fig,'fig09_heatmap_assignment_only',False)
    # J against min QCD Neff
    fig,ax=plt.subplots(1,3,figsize=(22,6.8))
    for a in ARCH:
        P=[pt(k) for k in pts(1,a) if ok(k,25) and np.isfinite(pt(k).J)]; mk='o' if a==O else 's'
        for i,g in enumerate((lambda p:p.minneff,lambda p:sum(x.sum() for x in p.b)**2/sum(x.sum() for x in p.v))):
            x=np.array([g(p) for p in P]);y=np.array([p.J for p in P]); c=np.array([p.Jc is not None for p in P]); ax[i].scatter(x[c],y[c],s=26,color=CO[a],marker=mk,label=NM[a]+', Combine'); ax[i].scatter(x[~c],y[~c],s=20,facecolors='none',edgecolors=CO[a],marker=mk,lw=.7,label=NM[a]+', approximate')
            t=np.sort(np.unique(x)); ax[i].step(t,[y[x>=v].min() for v in t],where='pre',color=CO[a],lw=2.2)
    for i in(0,1): ax[i].set_xscale('log'); ax[i].set_yscale('log'); ax[i].set_ylim(.015,1); ax[i].set_ylabel('$J$ [pb]'); [ax[i].axvline(v,color='#aaa',lw=.8,ls=':') for v in(5,10,25,45)]
    ax[0].set_xlabel(r'Smallest QCD $N_{eff}$ of the three $\alpha$ categories'); ax[1].set_xlabel(r'QCD $N_{eff}$, all categories together'); ax[0].legend(frameon=False,fontsize=11,loc='upper left'); ax[0].text(.97,.04,'lines: best $J$ if at least this $N_{eff}$ is required',transform=ax[0].transAxes,ha='right',fontsize=11)
    # third: which category limits
    for a in ARCH:
        for ps in AXS[1][2]:
            k=(a,(3.,.3,ps)) 
            if k in IX and pt(k).valid:
                p=pt(k); [ax[2].plot(1-ps,p.neff[c],marker='o' if a==O else 's',color=CO[a],mfc=['white',CO[a],CO[a]][c],alpha=[1,.45,1][c],ms=8) for c in range(3)]
        for c,ls in enumerate((':','--','-')): v=[(1-ps,pt((a,(3.,.3,ps))).neff[c]) for ps in AXS[1][2] if (a,(3.,.3,ps)) in IX and pt((a,(3.,.3,ps))).valid]; ax[2].plot(*zip(*v),color=CO[a],ls=ls,lw=1.5)
    ax[2].set_xscale('log');ax[2].set_yscale('log'); ax[2].invert_xaxis(); ax[2].axhline(25,color='#888',lw=1); ax[2].set_xlabel(r'$1-P(S)$ threshold ($\Delta R<3.0$, DP $>0.3$)'); ax[2].set_ylabel(r'QCD $N_{eff}$ of the category'); ax[2].legend(handles=[Line2D([],[],color=CO[a],lw=2,label=NM[a]) for a in ARCH]+[Line2D([],[],color='#444',ls=l,label=r'$\alpha$ '+t) for l,t in zip((':','--','-'),AL)],frameon=False); out(fig,'fig11_J_versus_QCD_Neff')
