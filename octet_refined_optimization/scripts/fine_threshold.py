"""Phase 3.7: J against a fine P(S) threshold at the (dR, DP) of the two selected classification points. Approximate likelihood; nothing is selected from it."""
from shared import *; from screen import many; import multiprocessing as mp
if __name__=='__main__':
    mp.set_start_method('fork'); z=np.load(DATA/'counts_fine_threshold.npz'); W=dict((k[0],(l,k)) for l,k in five()[3:]); T=[];R=[]
    items=[((str(a),(float(d),float(p),float(s))),q,g) for a,d,p,s,q,g in zip(z['arch'],z['dR'],z['DP'],z['PS'],z['qcd'],z['signal'])]+[(k,QC[IX[k]],SC[IX[k]]) for l,k in W.values()]
    for l,k in W.values():
        for d in KEYS:
            if d[0]==k[0] and d[1][:2]==k[1][:2] and d[1][2]>=.9985 and d!=k: items.append((d,QC[IX[d]],SC[IX[d]]))
    for k,q,g in sorted(items,key=lambda t:(t[0][0],-t[0][1][2])):
        l,w=W[k[0]]; assert k[1][:2]==w[1][:2],(k,w); P=C0.Pt(w,q=q,sg=g); r=dict(method=l,PS_min=k[1][2],selected=int(k==w),min_signal_Neff=P.minsig,**{f'QCD_raw_{AL[c]}':int(P.q[c].sum()) for c in range(3)},**{f'QCD_Neff_{AL[c]}':P.neff[c] for c in range(3)},QCD_yield=float(sum((WQ@x).sum() for x in P.q)),J_approx_pb=None); R.append(r)
        if P.valid and P.minsig>0: T.append((r,pack(P.b,P.v,P.sr)))
    for (r,_),l in zip(T,many([t for _,t in T])): r['J_approx_pb']=gm(l)
    write('fine_threshold_scan.csv',R)
    for l,k in W.values():
        x=[r for r in R if r['method']==l and r['J_approx_pb'] and r['min_signal_Neff']>=25]; J=np.array([r['J_approx_pb'] for r in x]); s=np.log(J[1:]/J[:-1]); i=int(np.argmax(abs(s))); print(l,'eligible',len(x),'J range',J.min(),J.max(),'largest step',s[i],x[i]['PS_min'],x[i+1]['PS_min'],'PS span',x[0]['PS_min'],x[-1]['PS_min']); b=J.min(); print('  within 5% of min:',[r['PS_min'] for r,j in zip(x,J) if j<1.05*b])
