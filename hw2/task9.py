from sympy import *
from IPython.display import display
from numpy import arange
import matplotlib.pyplot as plt

print('num1')
#9.1
x = symbols('x',positive = True)
y = Function('y')(x)
y_ = Derivative(y, x)
de = Eq(x+y*y_,0)

print(classify_ode(de,y))

#'1st_homogeneous_coeff_best', '1st_homogeneous_coeff_subs_indep_div_dep', '1st_homogeneous_coeff_subs_dep_div_indep
# => однородное

display(de)
dsol_cyl = dsolve(de, y)
display(dsol_cyl)

print('\n')

print('num2')
#9.2
x = symbols('x',positive = True)
y = Function('y')(x)
y_ = Derivative(y, x)
de = Eq(2*x*y*y_,y*y-x*x)

print(classify_ode(de,y))

#1st_homogeneous_coeff_best', '1st_homogeneous_coeff_subs_indep_div_dep', '1st_homogeneous_coeff_subs_dep_div_indep
# => однородное

display(de)
dsol_cyl = dsolve(de, y)
display(dsol_cyl)

print('\n')

print('num3')
#9.3
x = symbols('x',positive = True)
y = Function('y')(x)
y_ = Derivative(y, x)
de = Eq(x*x*y_,y*y)

print(classify_ode(de,y))

#1st_homogeneous_coeff_best', '1st_homogeneous_coeff_subs_indep_div_dep', '1st_homogeneous_coeff_subs_dep_div_indep
# => однородное

display(de)
dsol_cyl = dsolve(de, y)
display(dsol_cyl)

print('\n')

print('num4')
#9.4
x = symbols('x',positive = True)
y = Function('y')(x)
y_ = Derivative(y, x)
de = Eq((y+2*x)*y_,2*y-x)

print(classify_ode(de,y))

#1st_homogeneous_coeff_best', '1st_homogeneous_coeff_subs_indep_div_dep', '1st_homogeneous_coeff_subs_dep_div_indep
# => однородное

display(de)
dsol_cyl = dsolve(de, y)
display(dsol_cyl)
