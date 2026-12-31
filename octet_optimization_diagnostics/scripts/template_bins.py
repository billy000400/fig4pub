"""Section 3: content of every final histogram bin and its weight in the expected limit (approximate likelihood)."""
from common import *; from likelihood import limit; from concurrent.futures import ProcessPoolExecutor; import multiprocessing as mp, pickle
NB=[(b,a,p,t) for t,R in(('signal-only optimum',SIGONLY),('signal+QCD optimum',JOINT)) for (b,a),p in R.items()]
ax=[[1.2,1.4,1.6,1.8,2.,2.2,2.5,3.,3.5,INF],[0.,.3,.5,.6,.7,.8],[.9,.95,.98,.99,.995,.998,.999,.9995,.9998,.9999,.99995,.99998]]
have={(a,p) for _,a,p,_ in NB}
for b,a,p,t in list(NB):
    for i in(0,1,2):
        if i==2 and not b: continue
        j=ax[i].index(p[i])
        for st in(-1,1):
            if 0<=j+st<len(ax[i]):
                q=list(p); q[i]=ax[i][j+st]; q=tuple(q)
                if (a,q) in IX and (a,q) not in have and pt((a,q)).valid and pt((a,q)).minsig>0: have.add((a,q)); NB.append((b,a,q,'neighbour of '+name(p)))
def loo(args):
    a,p,m=args; P=pt((a,p)); s,b,v,vs,c=P.arr(m); n=len(s); j=M.index(m); cats=[x for x in range(3) if P.sr[x][j].sum()>0]; raw=np.concatenate([P.n[x] for x in cats])
    tests=[np.ones(n,bool)]+[np.arange(n)!=i for i in range(n)]+[raw>k for k in(1,2,3,4,9)]+[c!=x for x in range(3)]
    A=np.array(tests,float); L=limit(A*s,A*b,A*v,A*vs)*XS[m]
    idx=[(int(x),i) for x in cats for i in range(len(P.b[x]))]; info=s**2/(b+v); share=info/info.sum()
    return a,p,m,float(L[0]),dict(zip(idx,L[1:n+1]/L[0]-1)),dict(zip(idx,share)),(L[n+1:n+6]/L[0]).tolist(),(L[n+6:]/L[0]).tolist(),dict(zip(('n1','n2','n3','n4','n9'),[float(share[raw<=k].sum()) for k in(1,2,3,4,9)]))
if __name__=='__main__':
    mp.set_start_method('fork'); T=[(a,p,m) for _,a,p,_ in NB for m in M]
    with ProcessPoolExecutor(8) as ex: R=list(ex.map(loo,T,chunksize=1))
    LO={(a,p,m):r for (a,p,m),r in zip(T,R)}; pickle.dump(LO,open(HERE/'_loo.pkl','wb'))
    big=[]; summ=[]; slc=[]
    for b,a,p,t in NB:
        P=pt((a,p)); h=dict(role=t,**cut((a,p)))
        for c in range(3):
            for i,(lo,hi) in enumerate(P.edges(c)):
                n,B,V=P.n[c][i],P.b[c][i],P.v[c][i]; q=P.qs[c][:,i]; wm=WQ[q>0].max(); hs=int(np.flatnonzero(q>0)[0])
                d=dict(h,alpha=AL[c],final_bin=i,m2j_lo=lo,m2j_hi=hi,fine_bins_merged=P.g[c][i][1]-P.g[c][i][0],qcd_raw=int(n),qcd_sumw=B,qcd_sumw2=V,qcd_Neff=B*B/V,qcd_rel_stat_unc=math.sqrt(V)/B,qcd_expected_yield=B,largest_event_share_of_yield=wm/B,largest_event_share_of_sumw2=wm**2/V,heaviest_populated_slice=SL[hs],slices_populated=int((q>0).sum()))
                for j,m in enumerate(M):
                    r=P.sr[c][j][i]; d[f'signal_raw_{m}']=int(r); d[f'signal_yield_{m}']=r*WS[m]; d[f'info_share_{m}']=LO[a,p,m][5].get((c,i),0.); d[f'limit_increase_without_bin_{m}']=LO[a,p,m][4].get((c,i),0.)
                big.append(d)
                for j in np.flatnonzero(q>0): slc.append(dict(cut((a,p)),alpha=AL[c],final_bin=i,m2j_lo=lo,m2j_hi=hi,pthat_slice=SL[j],raw=int(q[j]),weight=WQ[j],sumw=q[j]*WQ[j],sumw2=q[j]*WQ[j]**2))
        N=np.concatenate(P.n); d=dict(h,J_combine_pb=P.Jc,final_bins=len(N),**{f'bins_raw_{x}':int((N==x).sum()) for x in(1,2,3)},bins_raw_lt5=int((N<5).sum()))
        for k,x in enumerate((1,2,3,4,9)):
            d[f'J_ratio_without_bins_raw_le{x}']=gm([LO[a,p,m][6][k] for m in M]); d[f'mean_info_share_bins_raw_le{x}']=float(np.mean([LO[a,p,m][8][f'n{x}'] for m in M]))
        for c in range(3): d['J_ratio_without_alpha_'+AL[c]]=gm([LO[a,p,m][7][c] for m in M])
        summ.append(d); print(a[:4],name(p),t[:12],d['J_combine_pb'] and round(d['J_combine_pb'],5),'approx',round(gm([LO[a,p,m][3] for m in M]),5),'bins',len(N),[d[f'bins_raw_{x}'] for x in(1,2,3)],d['bins_raw_lt5'],'infoshare<=1,<=4,<=9',[round(d[f'mean_info_share_bins_raw_le{x}'],2) for x in(1,4,9)],'Jratio drop<=1,<=4,<=9',[round(d[f'J_ratio_without_bins_raw_le{x}'],2) for x in(1,4,9)],'dropcat',[round(d['J_ratio_without_alpha_'+x],2) for x in AL])
    write('template_bins_final.csv',big); write('template_bins_by_pthat_slice.csv',slc); write('template_reliability_summary.csv',summ)
