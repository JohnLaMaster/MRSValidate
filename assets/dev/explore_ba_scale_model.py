"""Exploratory (D5 in MANUSCRIPT_UPDATES.md): pointwise coverage of regression-based
limits of agreement for linear, log-linear and adaptive Theil-Sen scale models.
Usage: python explore_ba_scale_model.py <n> <reps>. Not a publication run."""
import numpy as np, sys
from scipy import stats
rng=np.random.default_rng(12)
def ts(y,x):
    i,j=np.triu_indices(len(x),1); dx=x[j]-x[i]; k=dx!=0
    s=np.median((y[j]-y[i])[k]/dx[k]); return np.median(y-s*x), s
truths={"constant":lambda c:0.5+0*c,"linear 0.1+0.1c":lambda c:0.1+0.1*c,
 "proportional 0.08c":lambda c:0.08*c,"exp 0.15e^{0.15c}":lambda c:0.15*np.exp(0.15*c),
 "decreasing 0.8-0.05c":lambda c:0.8-0.05*c}
K=1.4826
def fits(c,r):
    a=np.abs(r); out={}
    i,s=ts(a,c); out["linear"]=lambda x,i=i,s=s:np.maximum(K*(i+s*x),1e-9)
    m=a>0; la=np.log(a[m]); cm=c[m]
    i1,s1=ts(la,cm); out["log-linear"]=lambda x,i=i1,s=s1:K*np.exp(i+s*x)
    # adaptive: the candidate whose standardized |r| shows least residual curvature:
    # split c at tertiles; standardized medians should be equal -> minimize spread of tertile medians of log(|r|/sd)
    def crit(f):
        z=np.log(a[m]/f(cm)); q=np.quantile(cm,[1/3,2/3])
        g=[np.median(z[cm<=q[0]]),np.median(z[(cm>q[0])&(cm<=q[1])]),np.median(z[cm>q[1]])]
        return np.ptp(g)
    out["adaptive"]=min((out["linear"],out["log-linear"]),key=crit)
    return out
n=int(sys.argv[1]); R=int(sys.argv[2]); grid=[1.5,6.5,11.5]
for name,sd in truths.items():
    acc={}
    for _ in range(R):
        c=rng.uniform(1,12,n); d=sd(c)*rng.normal(size=n)
        bi,bs=ts(d,c); r=d-(bi+bs*c)
        for k,f in fits(c,r).items():
            cond=[1-2*stats.norm.sf(1.96*f(np.array([g]))[0]/sd(np.array([g]))[0]) for g in grid]
            acc.setdefault(k,[]).append([np.mean(cond)]+cond)
    print(f"{name:22s}", "  ".join(f"{k}: {np.mean(v,0)[1]*100:4.1f}/{np.mean(v,0)[2]*100:4.1f}/{np.mean(v,0)[3]*100:4.1f}" for k,v in acc.items()))
