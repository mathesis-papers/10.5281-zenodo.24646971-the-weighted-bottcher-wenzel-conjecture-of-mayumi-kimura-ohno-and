#!/usr/bin/env python3
"""Exact identity and sharpness checks; requires SymPy >=1.13. No floating point."""
import json
import sympy as s
I=s.I
star=lambda A:A.conjugate().T
tr=lambda A:s.trace(A)
expand=lambda A:A.applyfunc(s.expand)
f=lambda A:s.expand(tr(star(expand(A))*expand(A)))
comm=lambda A,B:expand(A*B-B*A)
zero=lambda A:all(e==0 for e in expand(A))
checks=[]
for n in range(1,5):
    A=s.Matrix(n,n,lambda i,j:((2*i+3*j+1)%7-3)+I*((3*i+j+2)%5-2))
    B=s.Matrix(n,n,lambda i,j:((i+4*j+3)%5-2)+I*((2*i+3*j+1)%7-3))
    Y=s.Matrix(n,n,lambda i,j:(i+1)*(-1)**j+I*(j+1))
    S=expand(star(B)*B+B*star(B));R=expand(star(B)*A+A*star(B))
    assert s.expand(f(comm(A,B))+f(R)-tr(S*(star(A)*A+A*star(A))))==0
    assert s.expand(tr(S*A)-tr(R*B))==0
    v=s.Matrix([s.Integer(j+1)+I*(j%2) for j in range(n)])
    U=expand(s.eye(n)-2*(v*star(v))/f(v))
    assert zero(star(U)*U-s.eye(n))
    for rank in range(n+1):
        P=expand(U*s.diag(*([1]*rank+[0]*(n-rank)))*star(U))
        assert zero(star(P)-P) and zero(P*P-P)
        Z=expand(Y*P);H=expand(P*A*P);K=expand(P*star(A)*A*P)
        pencil=A*star(A)*Z-A*Z*star(H)-star(A)*Z*H
        assert zero(comm(A,comm(star(A),Z))*P-pencil-Z*K)
        assert s.expand(f(comm(star(A),Z))-tr(star(Z)*comm(A,comm(star(A),Z))*P))==0
        assert s.expand(tr(star(comm(A,B)*P)*Y)-tr(star(B)*comm(star(A),Y*P)))==0
        assert s.expand(tr(star(Z)*Z*K)-f((A*P)*star(Z)))==0
        assert s.expand(tr(star(A)*A*P)-f(A*P))==0
        checks.append({'dimension':n,'projection_rank':rank,'exact_trace_and_projection_identities':'pass'})
# Principal-minor check of the actual projection operator norm estimate in
# two non-scalar equality-family cases, with a complex, non-coordinate P.
operator_checks=[]
n=2;v=s.Matrix([1,I*2]);U=expand(s.eye(n)-2*(v*star(v))/f(v))
for name,A in [('nilpotent',s.Matrix([[0,0],[1,0]])),('Hermitian',s.diag(1,-1))]:
    ad=s.zeros(4)
    for i in range(2):
        for j in range(2):
            E=s.zeros(2);E[i,j]=1;V=comm(A,E)
            ad[:,2*i+j]=s.Matrix([V[a,b] for a in range(2) for b in range(2)])
    ad2=star(ad)*ad;ev=ad2.eigenvals();k=max(ev)
    g=s.simplify(2*f(A)-k);assert g==0
    for rank in range(3):
        P=expand(U*s.diag(*([1]*rank+[0]*(2-rank)))*star(U))
        T=s.zeros(4)
        for i in range(2):
            for j in range(2):
                E=s.zeros(2);E[i,j]=1;V=comm(A,E)*P
                T[:,2*i+j]=s.Matrix([V[a,b] for a in range(2) for b in range(2)])
        bound=f(A)+2*f(A*P);D=expand(bound*s.eye(4)-star(T)*T)
        from itertools import combinations
        for r in range(1,5):
            for ids in combinations(range(4),r):
                det=s.simplify(D.extract(ids,ids).det());assert det>=0
        operator_checks.append({'A':name,'rank':rank,'g':str(g),'bound':str(bound),'all_principal_minors_nonnegative':True})
# The defect expansion and square completion are polynomial identities.
a,b,u,c,d,t,x,y=s.symbols('a b u c d t x y',real=True)
assert s.expand((2+t)*(a+t*b)*u-(c+t*d)-((2*a*u-c)+t*((a+2*b)*u-d)+t*t*b*u))==0
assert s.expand(x*x-2*t*x*y+t*t*y*y-(x-t*y)**2)==0
A=s.Matrix([[0,0],[1,0]]);B=star(A);W=s.diag(2,5)
lhs=tr(star(comm(A,B))*comm(A,B)*W)
rhs=(1+s.Rational(5,2))*tr(star(A)*A*W)*f(B)
assert lhs==rhs==7
print(json.dumps({'arithmetic':'exact Q(i), no numerical approximations used in assertions','matrix_identity_cases':checks,'projection_operator_cases':operator_checks,'defect_expansion':'zero polynomial','square_completion':'zero polynomial','sharpness':{'left':str(lhs),'right':str(rhs)}},indent=2))
