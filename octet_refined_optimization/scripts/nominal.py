"""Phase 1, Combine step. `build <dir>` writes the cards of the candidates in data/_need.txt; `ingest <raw.csv>` stores limits; `select` applies the frozen prescription and saves the four working points."""
from cards import *; from screen import strategy, neighbours
def f(x): return 'none' if math.isinf(x) else x
def key(l): return eval(l,{'inf':INF,'np':np})
if __name__=='__main__' and sys.argv[1]=='build':
    J=[]
    for l in open(DATA/'_need.txt').read().split('\n'):
        if l: k=key(l); J+=[f'n_{label(k)} {m}' for m in write_nominal(sys.argv[2],k,'n_'+label(k))]
    (Path(sys.argv[2]).parent/'jobs_n.txt').write_text('\n'.join(J)+'\n'); print(len(J))
if __name__=='__main__' and sys.argv[1]=='ingest':
    nm={'n_'+label(k):k for k in KEYS}; O_=[]; bad=collections.Counter(); g=DATA/'combine_limits_refined_grid.csv'; seen=set()
    if g.exists():
        for r in csv.DictReader(open(g)): O_.append(r); seen.add((r['architecture'],float(r['dR_max']),float(r['DP_min']),float(r['PS_min']),r['mode'],int(r['mass_GeV'])))
    for r in csv.reader(open(sys.argv[2])):
        if r[0] not in nm: continue
        k=nm[r[0]]; q=[float(x) for x in r[3:8]]
        if not(int(r[8])==5 and all(0<a<b<99.9 for a,b in zip(q,q[1:]))): bad[r[0]]+=1; continue
        if (k[0],*k[1],r[1],int(r[2])) in seen: continue
        x=XS[int(r[2])]; O_.append(dict(architecture=k[0],dR_max=k[1][0],DP_min=k[1][1],PS_min=k[1][2],mode=r[1],mass_GeV=r[2],median_limit_pb='%.10g'%(q[2]*x),minus2sigma_pb='%.10g'%(q[0]*x),minus1sigma_pb='%.10g'%(q[1]*x),plus1sigma_pb='%.10g'%(q[3]*x),plus2sigma_pb='%.10g'%(q[4]*x)))
    with open(g,'w',newline='') as h: w=csv.DictWriter(h,list(O_[0]),lineterminator='\n'); w.writeheader(); w.writerows(O_)
    print(len(O_),'rows; failed',dict(bad))
if __name__=='__main__' and sys.argv[1]=='select':
    JC=gm(combine('cms')); best={}; rows=[]; todo=set()
    for st in(0,1):
        for a in ARCH:
            E=[k for k in strategy(st,a) if ok(k,25)]; C=sorted([k for k in E if pt(k).Jc],key=lambda k:(pt(k).Jc,-k[1][0],k[1][1],k[1][2])); b=C[0]; todo|={k for k in E if not pt(k).Jc and pt(k).Ja<1.05*pt(b).Jc}|{n for n in neighbours(b,st) if pt(n).valid and pt(n).minsig>0 and not pt(n).Jc}; best[a,st]=b
            print('classification ' if st else 'assignment_only',a,name(b[1]),'J %.5f'%pt(b).Jc,'Nsig',pt(b).minsig,'Neff',np.round(pt(b).neff,1),'| next',[(name(k[1]),round(pt(k).Jc,5),pt(k).minsig) for k in C[1:5]])
    print('candidates still without Combine:',len(todo)); (DATA/'_need.txt').write_text('\n'.join(repr(k) for k in sorted(todo,key=str)))
    d=[(k,pt(k).Ja/pt(k).Jc-1) for k in KEYS if k not in OLD and pt(k).Jc and np.isfinite(pt(k).Ja)]; x=np.array([v for _,v in d]); print('approximate/Combine J, new points',len(x),'max |dev| %.4f'%abs(x).max(),'signed mean %.5f'%x.mean())
    for a in ARCH: assert pt(best[a,1]).Jc<=pt(best[a,0]).Jc
    if not todo:
        for a,s in STRAT:
            st=int(s!='assignment_only'); k=best[a,st]; P=pt(k); L=combine(k); o=best[PW,st]; rows.append(dict(architecture=a,strategy=s,**{x:y for x,y in cut(k).items() if x!='architecture'},J_combine_pb=P.Jc,improvement_over_cms=JC/P.Jc,classification_over_assignment=pt(best[a,0]).Jc/P.Jc if st else None,original_over_pairwise=pt(best[O,st]).Jc/pt(o).Jc,minimum_signal_Neff=P.minsig,minimum_signal_mass_GeV=M[int(np.argmin(P.nsig))],**{f'QCD_Neff_{AL[c]}':P.neff[c] for c in range(3)},**{f'QCD_raw_{AL[c]}':int(P.n[c].sum()) for c in range(3)},**{f'QCD_yield_{AL[c]}':float(P.b[c].sum()) for c in range(3)},evaluated_in='earlier grid' if k in OLD else 'refined grid',**{f'limit_m{m}_pb':v for m,v in zip(M,L)}))
        write(sys.argv[2] if len(sys.argv)>2 else 'refined_nominal_working_points.csv',rows)
