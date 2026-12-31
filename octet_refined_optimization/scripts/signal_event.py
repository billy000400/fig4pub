"""Phase 3.5: limit without one simulated signal event, for every occupied bin, method and mass (approximate likelihood). `build <dir>`: the largest case at each mass 500-700 GeV in Combine; `ingest <raw.csv>`."""
from cards import *; from concurrent.futures import ProcessPoolExecutor; import multiprocessing as mp
def job(t):
    lab,k,j=t; P=get(k); m=M[j]; S0=np.zeros((3,NB));B=S0.copy();V=S0.copy(); C=[]
    for c in range(3): n=len(P.b[c]); S0[c,:n]=P.sr[c][j]; B[c,:n]=P.b[c]; V[c,:n]=P.v[c]
    T=[S0]
    for c,i in zip(*np.nonzero(S0)): x=S0.copy(); x[c,i]-=1; T.append(x); C.append((c,i))
    T=np.stack(T); on=(T.sum(-1)>0)[...,None]; f=lambda x:x.reshape(len(T),-1); L=limit(f(T)*WS[m],f(B*on),f(V*on),f(T)*WS[m]**2); r=L[1:]/L[0]-1; q=int(np.argmax(r)); c,i=C[q]; a,b=P.g[c][i]
    return dict(method=lab,mass_GeV=m,signal_events=int(S0.sum()),alpha=AL[c],bin=int(i),m_lo=FE[c][a],m_hi=FE[c][b],signal_events_in_bin=int(S0[c,i]),qcd_yield_in_bin=B[c,i],limit_change_approx=r[q])
if __name__=='__main__':
    F=dict(five()); fn=OUT/'signal_event_removal.csv'
    if len(sys.argv)<2:
        mp.set_start_method('fork')
        with ProcessPoolExecutor(8) as ex: R=list(ex.map(job,[(l,k,j) for l,k in F.items() for j in range(11)]))
        write('signal_event_removal.csv',R)
        for r in R:
            if r['mass_GeV']<=800 or r['limit_change_approx']>.05: print(r)
    elif sys.argv[1]=='build':
        J=[]
        for r in csv.DictReader(open(fn)):
            m=int(r['mass_GeV'])
            if m>700: continue
            l=r['method']; P=get(F[l]); S=[x.copy() for x in P.sr]; S[AL.index(r['alpha'])][M.index(m)][int(r['bin'])]-=1; n=f"s_{SHORT[list(F).index(l)]}__{m}"; write_set(sys.argv[2],n,edges_of(P),P.b,P.v,S); J.append(f'{n} {m}')
        (Path(sys.argv[2]).parent/'j.txt').write_text('\n'.join(J)+'\n')
    else:
        X={(r[0][2:].split('__')[0],int(r[2])):float(r[5]) for r in csv.reader(open(sys.argv[2])) if r[0].startswith('s_')}; R=list(csv.DictReader(open(fn)))
        for r in R:
            i=list(F).index(r['method']); m=int(r['mass_GeV']); r['limit_change_combine']=X[SHORT[i],m]*XS[m]/combine(F[r['method']])[M.index(m)]-1 if (SHORT[i],m) in X else None
            if r['limit_change_combine'] is not None: print(r['method'],m,r['limit_change_approx'],r['limit_change_combine'])
        write('signal_event_removal.csv',R)
