import numpy as np
import matplotlib.pyplot as plt
from scipy import integrate

def pendulum(t, y):
    x, v = y  # extracts the x and v values from the tuple
    dydt = np.array([v, -x])  # generates an array with the rates of change: dxdt = v, dvdt = -x
    return dydt

x0 = 0
v0 = 1
y0 = (x0, v0)
t0 = 0
tf = 10*np.pi
n = 1001
t = np.linspace(t0, tf, n)

result = integrate.solve_ivp(fun=pendulum,  # The function defining the derivative
                                 t_span=(t0, tf),  # Initial and final times
                                 y0=y0,  # Initial state
                                 method="RK45",  # Integration method
                                 t_eval=t)
x = result.y[0]
v = result.y[1]



fig, ax = plt.subplots(1,2)
ax[0].plot(t, x,'k-', label="x(t)")
ax[0].plot(t, v,'k--', label="v(t)")
ax[0].plot(t,np.sin(t),'k:',label="Exact Solution")
ax[0].set_title("Simple Harmonic Oscillator")
ax[0].set_xlabel("Time(s)")
ax[0].set_ylabel("y")
ax[0].legend()

ax[1].plot(v, x, 'k', label="x vs. v")
ax[1].set_title("Phase space")
ax[1].set_xlabel("position")
ax[1].set_ylabel("velocity")
ax[1].legend()






plt.show()

