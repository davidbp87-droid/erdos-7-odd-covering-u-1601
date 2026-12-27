#!/usr/bin/env python3
"""Second, independent MILP encoding for the hard rows of u(M), 1203<=M<=1601.

Gauge symmetry: writing Z/M via CRT as product of Z/p^a, translating each
coordinate independently permutes residues and sends each chosen class mod d
to another class mod d. Hence we may fix r_{p^a}=0 for every prime power
p^a || M. Scaling coordinate p by a unit preserves r_{p^a}=0 and sends a
nonzero r_p (a>1) to 1, so r_p in {0,1}. This is a different symmetry
reduction from solve7.py (diagonal translation + scaling).
Re-solves every row whose method is MILP / Fang / Bendkule and asserts the
optimum equals the tabulated u. Solver-trusted optimality (HiGHS)."""
import csv, os, sys, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
OUT=os.path.dirname(os.path.abspath(__file__))
def factor(M):
    f={};m=M;p=3
    while p*p<=m:
        while m%p==0:f[p]=f.get(p,0)+1;m//=p
        p+=2
    if m>1:f[m]=1
    return f
def gauge_u(M,time_limit=900):
    f=factor(M); ds=[d for d in range(2,M) if M%d==0]
    fixed={p**a for p,a in f.items()}
    idx={};n=0
    for d in ds:
        rs=[0] if d in fixed else ([0,1] if d in f else range(d))
        for r in rs: idx[(d,r)]=n;n+=1
    y0=n;n+=M
    c=np.zeros(n);c[y0:]=1
    A=lil_matrix((len(ds)+M,n));lo=[];hi=[]
    for i,d in enumerate(ds):
        for (dd,r),j in idx.items():
            if dd==d:A[i,j]=1
        lo.append(1);hi.append(1)
    for x in range(M):
        i=len(ds)+x;A[i,y0+x]=1
        for d in ds:
            if (d,x%d) in idx:A[i,idx[(d,x%d)]]+=1
        lo.append(1);hi.append(np.inf)
    res=milp(c,integrality=np.ones(n),bounds=Bounds(0,1),
             constraints=LinearConstraint(A.tocsr(),lo,hi),
             options={'time_limit':time_limit,'mip_rel_gap':0})
    assert res.status==0,(M,res.status,res.fun)
    return int(round(res.fun))-1
def main():
    rows=list(csv.DictReader(open(os.path.join(OUT,'u_values.csv'))))
    sel=[r for r in rows if any(k in r['method'] for k in ('MILP','Fang','Bendkule'))]
    if len(sys.argv)>1: sel=[r for r in sel if int(r['M']) in map(int,sys.argv[1:])]
    for r in sel:
        M=int(r['M']);t=time.time();u=gauge_u(M)
        print(M,'tabulated',r['u'],'gauge-MILP',u,round(time.time()-t,2),flush=True)
        assert u==int(r['u']),(M,u,r['u'])
    print('PASS gauge second encoding rows',len(sel))
if __name__=='__main__':main()
