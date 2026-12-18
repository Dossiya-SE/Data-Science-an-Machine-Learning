import numpy as np
import json
from pathlib import Path
rng=np.random.default_rng(42)
n,p,k=12,5,2
U=np.linalg.qr(np.column_stack([np.ones(n),rng.normal(size=(n,p))]))[0][:,1:]
V=np.linalg.qr(rng.normal(size=(p,p)))[0]
s=np.array([5.,3.,2.,1.,.5]); X=U@np.diag(s)@V.T
K=V[:,:k]; P=K@K.T; A=np.array([[2.,.4],[.2,1.]])
rows=[]
def check(name,actual,ref):
 a,b=np.asarray(actual),np.asarray(ref); d=float(np.linalg.norm(a-b)); t=float(1e-12+1e-10*np.linalg.norm(b)); rows.append(dict(test=name,observed=a.tolist(),reference=b.tolist(),discrepancy=d,tolerance=t,passed=d<=t))
check('5.1 reconstruction error',np.linalg.norm(X-X@P)**2,sum(s[k:]**2))
check('5.2 invertible transformation',K@np.linalg.inv(A)@A@K.T,P)
Xr=U@np.diag([5.,3.,2.,0.,0.])@V.T; C=np.array([[1.,2.],[.3,.4]]); B=K@np.linalg.inv(A)@(A@K.T+C@V[:,3:].T)
check('5.3 null-space invariance',np.linalg.norm(Xr@B.T-Xr@P),0.)
check('5.3 nonzero null-space action',np.linalg.norm(B@V[:,3:]),np.linalg.norm(np.linalg.inv(A)@C))
for gap in [1.,.001]:
 S=V@np.diag([4.,2.+gap,2.,1.,.5])@V.T; E=rng.normal(size=(p,p)); E=(E+E.T)/2; E*=gap*.1/np.linalg.norm(E,2); eps=np.linalg.norm(E,2); H=np.linalg.eigh(S+E)[1][:,-k:]; obs=np.linalg.norm(H@H.T-P,2); bound=eps/(gap-eps); rows.append(dict(test=f'5.4 gap {gap}',observed=float(obs),reference=float(bound),discrepancy=float(max(0,obs-bound)),tolerance=1e-12,passed=bool(obs<=bound+1e-12)))
Q=np.array([[.6,-.8],[.8,.6]]); W=Q@K.T
check('5.5 tied orthogonality',W@W.T,np.eye(k)); check('5.5 tied reconstruction',W.T@W,P)
N=np.array([[1.,0.],[.6,.8]]); check('5.6 unit norms',np.diag(N@N.T),np.ones(k)); check('5.6 nonorthogonality',(N@N.T)[0,1],.6)
G=A@A.T; l,T=np.linalg.eigh(G); root=T@np.diag(np.sqrt(l))@T.T; Wn=np.linalg.solve(root,A@K.T); Dn=K@np.linalg.inv(A)@root; check('5.6 orthonormalization',Wn@Wn.T,np.eye(k)); check('5.6 preserved product',Dn@Wn,P)
Z=X@W.T; L=np.diag(s[:k]**2/(n-1)); check('5.7 covariance',Z.T@Z/(n-1),Q@L@Q.T)
Z=X@K; cov=Z.T@Z/(n-1); check('5.8 decorrelation',cov-np.diag(np.diag(cov)),np.zeros((k,k))); check('5.8 error',np.linalg.norm(X-X@P)**2,sum(s[k:]**2))
Xt=U@np.diag([5.,5.,2.,1.,.5])@V.T; Z=Xt@W.T; check('5.9 repeated eigenvalues',Z.T@Z/(n-1),25/(n-1)*np.eye(k)); check('5.9 reconstruction',np.linalg.norm(Xt-Xt@W.T@W)**2,5.25)
print(json.dumps(rows,indent=2)); Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n'); assert all(r['passed'] for r in rows)
