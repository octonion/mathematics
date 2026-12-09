\ Effectivity-certificate LP for pure E8^2 at T=26.
\ Variables are a1,a2 in P=b0-a1*b1-a2*b2; unit is fixed to 1.
\ Exact optimum: a1=a2=5/6, objective=-1/3.
\ Multiplying P by 6 gives L=6*b0-5*b1-5*b2 and L.b0=-2.
Minimize
 objective: 10 a1 + 10 a2 - 17 unit
Subject To
 gauge1: 12 a1 - 10 unit >= 0
 gauge2: 12 a2 - 10 unit >= 0
 estring1: a1 - unit <= 0
 estring2: a2 - unit <= 0
Bounds
 0 <= a1
 0 <= a2
 unit = 1
End
