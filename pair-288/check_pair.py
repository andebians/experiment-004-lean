"""Check of the pairs G_B, H_B for B = C3 and C5 (orders 288 and 800), Python standard library only.

Written from the presentation in Section 3 of the article, without GAP and without the other programs here.
For every t modulo the exponent it compares an exact canonical form of the functional graphs of x -> x^t,
and it prints the invariant of Section 3.3 that excludes a common bijection for the exponents 2 and m:
the numbers of square roots of w^2 for the w with w^m = z_0 and exactly 4m square roots.
"""
from collections import Counter
import itertools
def make(m,v):
    def tau(k):
        i,a,b=k
        return ((i+2*b)%4,(i+a)%2,b) if v=='G' else (i,(a+b)%2,b)
    def qm(x,y):
        (i,a,b,e),(j,c,d,f)=x,y
        k=(j,c,d)
        if e: k=tau(k)
        return ((i+k[0])%4,(a+k[1])%2,(b+k[2])%2,(e+f)%2)
    def mul(x,y):
        s1=(-1)**x[2][0]; s2=(-1)**(x[2][0]+x[2][3])
        return ((x[0]+s1*y[0])%m,(x[1]+s2*y[1])%m,qm(x[2],y[2]))
    E=[(a,b,q) for a in range(m) for b in range(m) for q in itertools.product(range(4),range(2),range(2),range(2))]
    return E,mul
def canon(f):
    n=len(f); ind=[0]*n
    for y in f: ind[y]+=1
    ch=[[] for _ in f]; code=[None]*n; st=[i for i in range(n) if ind[i]==0]; d=ind[:]
    ids=canon.ids
    g=lambda t: ids.setdefault(t,len(ids))
    while st:
        x=st.pop(); code[x]=g(('t',tuple(sorted(ch[x])))); y=f[x]; ch[y].append(code[x]); d[y]-=1
        if d[y]==0: st.append(y)
    seen=set(); C=Counter()
    for x in range(n):
        if code[x] is None and x not in seen:
            cyc=[];y=x
            while y not in seen: seen.add(y); cyc.append(tuple(sorted(ch[y]))); y=f[y]
            C[min(tuple(cyc[i:]+cyc[:i]) for i in range(len(cyc)))]+=1
    return C
canon.ids={}
for m in (3,5):
    R={}
    for v in 'GH':
        E,mul=make(m,v); ix={x:i for i,x in enumerate(E)}; one=(0,0,(0,0,0,0))
        import random; random.seed(1)
        assert all(mul(mul(a,b),c)==mul(a,mul(b,c)) for a,b,c in (random.sample(E,3) for _ in range(3000)))
        P=[[ix[one]]*len(E)]
        for t in range(1,4*m+1): P.append([ix[mul(E[p],E[i])] for i,p in enumerate(P[-1])])
        assert all(p==ix[one] for p in P[4*m])
        r=Counter(P[2]); w0=ix[(0,0,(2,0,0,0))]
        S=[w for w in range(len(E)) if P[m][w]==w0 and r[w]==4*m]
        R[v]=[canon(P[t]) for t in range(4*m)],Counter(r[P[2][w]] for w in S)
    assert R['G'][0]==R['H'][0] and R['G'][1]!=R['H'][1]
    print(m,len(E),'all digraphs agree:',all(a==b for a,b in zip(R['G'][0],R['H'][0])),'invariant',R['G'][1],R['H'][1])
print('PAIR CHECK: PASS')
