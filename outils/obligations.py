#!/usr/bin/env python3
"""Calculs obligataires servant à contrôler les chiffres des fiches (taux annuels composés, flux annuels sauf mention)."""
from math import exp, log

def flux(N, c, n, R=None):
    R = N if R is None else R
    return [(k, c*N + (R if k == n else 0)) for k in range(1, n+1)]
def prix(F, r): return sum(f/(1+r)**t for t, f in F)
def duration(F, r): return sum(t*f/(1+r)**t for t, f in F)/prix(F, r)
def sensibilite(F, r): return duration(F, r)/(1+r)
def G(F, r): return sum(t*(t+1)*f/(1+r)**t for t, f in F)/prix(F, r)          # convexité « brute »
def convexite(F, r): return G(F, r)/(1+r)**2                                   # V''/V
def tra(F, P, a=-0.9, b=1.0):
    for _ in range(200):
        m = (a+b)/2
        a, b = (m, b) if prix(F, m) > P else (a, m)
    return (a+b)/2
def bootstrap_annuel(prix_coupon):  # [(P, c, N)] échéances 1..n
    B = []
    for P, c, N in prix_coupon:
        B.append((P - c*N*sum(B))/(N*(1+c)))
    return B, [b**(-1/(k+1))-1 for k, b in enumerate(B)]

if __name__ == "__main__":
    F = flux(1000, .10, 8); i, di = .10, .008
    print("Titre 1000, 10 %%, 8 ans, i=10 %% : P=%.3f D=%.4f S=%.4f G=%.3f C=%.4f" % (prix(F,i), duration(F,i), sensibilite(F,i), G(F,i), convexite(F,i)))
    P = prix(F,i); S = sensibilite(F,i); C = convexite(F,i)
    print("P(10.8%%) exact=%.3f ordre1=%.3f ordre2=%.3f" % (prix(F,i+di), P*(1-S*di), P*(1-S*di+.5*C*di**2)))
    z = {.25: 4*log(1+2*0+ (2.5/97.5)), .5: 2*log(1+5/95), 1: log(100/90)}
    z[1.5] = -log((96-4*exp(-z[.5]*.5)-4*exp(-z[1]))/104)/1.5
    z[2] = -log((101.5-6*exp(-z[.5]*.5)-6*exp(-z[1])-6*exp(-z[1.5]*1.5))/106)/2
    print("ZC continus", {k: round(v*100, 4) for k, v in z.items()})
    B4 = 100*1.1*1.12**2+100*1.12**2+100*1.12+100; V4 = sum(100/1.12**k for k in range(1,5))+1000/1.12**4
    print("B4=%.3f V4=%.3f r*=%.4f%%" % (B4, V4, ((B4+V4)/1000)**.25*100-100))
    B7 = 100*1.1*1.12**5+sum(100*1.12**k for k in range(0,6)); V7 = 1100/1.12
    print("B7=%.3f V7=%.3f r*=%.4f%%" % (B7, V7, ((B7+V7)/1000)**(1/7)*100-100))
