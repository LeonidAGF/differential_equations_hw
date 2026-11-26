from sympy import *
from IPython.display import display
from numpy import arange
import matplotlib.pyplot as plt



h = symbols('h')
M,g,R,T,P0,r = symbols('M,g,R,T,P0,r',positive = True)
P = Function('P')(h)

#ode = Eq(diff(P,h),-M*g/(R*T)*P)
ode = Eq(diff(P,h),r*g)
ic = {P.subs(h,0):P0}
dsol = dsolve(ode,ics=ic)
display(dsol)

par = {R:8.314, M:0.029, g:9.8, P0:101325,r:1000}
ds = dsol.rhs.subs(par)
display(ds)

fP = lambdify([h],ds)
print(fP(10))