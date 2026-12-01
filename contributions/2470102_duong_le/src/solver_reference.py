"""Reference optimization, not a group decision. W is unnormalized; one row of B per edge."""
import numpy as np
from scipy.linalg import cho_factor, cho_solve

def graph_matrices(G,y):
    n=len(y); assert np.asarray(y).shape==(n,) and np.isfinite(y).all()
    assert not G.is_directed() and not G.is_multigraph() and set(G)==set(range(n))
    edges=sorted((min(i,j),max(i,j),float(d['weight'])) for i,j,d in G.edges(data=True))
    B=np.zeros((len(edges),n)); w=np.array([e[2] for e in edges])
    assert np.isfinite(w).all() and (w>0).all()
    for k,(i,j,_) in enumerate(edges):
        assert i!=j; B[k,i]=1; B[k,j]=-1
    L=B.T@(w[:,None]*B)
    return B,w,L

def objective(m,x,y,B,w,L,lam,delta):
    r=x-y
    if m=='M2': f=np.abs(r).sum()
    elif m=='M3':
        a=np.abs(r); f=np.where(a<=delta,.5*r*r,delta*a-.5*delta**2).sum()
    else: f=.5*r@r
    return float(f+(lam*(w@np.abs(B@x)) if m=='M4' else .5*lam*x@L@x))

def solve_ref(m,y,B,w,L,lam,delta=.5,maxiter=20000):
    assert m in ['M1','M2','M3','M4'] and np.isfinite(lam) and lam>=0 and np.isfinite(delta) and delta>0
    n=len(y); I=np.eye(n); rho=1.; hist=[]
    obj=lambda x: objective(m,x,y,B,w,L,lam,delta)
    if m=='M1' or lam==0:
        x=np.linalg.solve(I+lam*L,y); err=np.linalg.norm((I+lam*L)@x-y)/max(1,np.linalg.norm(y));
        return x,dict(iterations=1,stationarity=float(err),primal=0.,dual=0.,subgrad_error=0.,converged=bool(err<1e-10),history=[obj(y),obj(x)],solver='linear solve')
    if m=='M3':
        # Lipschitz gradient: 1 + lambda * lambda_max(L). Constant step <= 1/Lipschitz.
        step=1/(1+lam*np.linalg.eigvalsh(L)[-1]);x=y.copy();hist=[obj(x)]
        for k in range(1,maxiter+1):
            g=np.clip(x-y,-delta,delta)+lam*L@x
            if np.linalg.norm(g,np.inf)<=1e-8: break
            x=x-step*g;hist.append(obj(x))
        err=float(np.linalg.norm(np.clip(x-y,-delta,delta)+lam*L@x,np.inf))
        return x,dict(iterations=len(hist)-1,stationarity=err,primal=0.,dual=0.,subgrad_error=0.,converged=bool(err<=1e-8),history=hist,solver='gradient descent',step=float(step))
    # Split z=A x-b. M2: A=I,b=y, f=lambda/2 x'Lx. M4: A=B,b=0, f=1/2||x-y||².
    tv=m=='M4'; A=B if tv else I; b=np.zeros(len(B)) if tv else y
    Q=I if tv else lam*L; c=y if tv else np.zeros(n)
    fac=cho_factor(Q+rho*A.T@A); x=y.copy();z=A@x-b;u=np.zeros_like(z);hist=[obj(x)]
    threshold=lam*w/rho if tv else np.ones(n)/rho
    for k in range(1,maxiter+1):
        old=z.copy(); x=cho_solve(fac,c+rho*A.T@(b+z-u)); a=A@x-b;v=a+u
        z=np.sign(v)*np.maximum(np.abs(v)-threshold,0);u+=a-z; hist.append(obj(x))
        rp=np.linalg.norm(a-z); rd=rho*np.linalg.norm(A.T@(z-old)); ep=np.sqrt(len(z))*1e-8+1e-7*max(np.linalg.norm(a),np.linalg.norm(z));ed=np.sqrt(n)*1e-8+1e-7*np.linalg.norm(rho*A.T@u)
        if rp<=ep and rd<=ed:break
    p=rho*u; bound=lam*w if tv else np.ones(n)
    se=float(np.max(np.abs(p-np.where(np.abs(z)>1e-10,bound*np.sign(z),np.clip(p,-bound,bound)))))
    stat=float(np.linalg.norm(Q@x-c+A.T@p,np.inf))
    return x,dict(iterations=k,stationarity=stat,primal=float(rp),dual=float(rd),eps_primal=float(ep),eps_dual=float(ed),subgrad_error=se,converged=bool(rp<=ep and rd<=ed and stat<=1e-5 and se<=1e-8),history=hist,solver='ADMM')

CONFIG={'M1':(.5,.5),'M2':(.5,.5),'M3':(.2,.5),'M4':(.5,.5)}
