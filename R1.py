import numpy as np
import matplotlib.pyplot as plt
from scipy import integrate

a = [1, 4, 1]
b = [1, 1, 4]

def nonlinear1(t, y, a, b):
    return -a * (y**3) + b * np.sin(t)
    

# define the initial variables
y0 = np.array([0])  # initial state at t = 0
t0 = 0  # initial time
tf = 20  # final time
n = 101  #no. of points

for ai, bi in zip(a, b):
    t = np.linspace(t0, tf, n)
    result = integrate.solve_ivp(
        fun=lambda t, y: nonlinear1(t, y, ai, bi),
        t_span=(t0, tf),
        y0=y0,
        method="RK45",
        t_eval=t
    )
    

    # Read the solution and time from the array returned by Scipy
    y = result.y[0]
    t = result.t

    # plot the solution
    
    plt.plot(t,y,'.', label=f"a={ai}, b={bi}")
    plt.title(label="Graph of Eqn.??")
    plt.xlabel("Time(s)")
    plt.ylabel("Values of y")
    plt.legend()
    plt.show()


