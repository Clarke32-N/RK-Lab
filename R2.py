import numpy as np
import matplotlib.pyplot as plt
from scipy import integrate

t0 = 0
y0 = np.array([0])
V = 10
R = 50
L = 100
h = 0.5
tf = 50
def diff_rl(t, I):
    dI_dt = (V - (R*I)) / L
    return dI_dt

def exact_solution_rl(V, R, L, t):
    return (V / R) * (1 - np.exp(-(R*t) / L))
    I
t = np.linspace(t0, tf, 200)
result = integrate.solve_ivp(fun=diff_rl,  # The function defining the derivative
                                 t_span=(t0, tf),  # Initial and final times
                                 y0=y0,  # Initial state
                                 method="RK45", # Integration method
                                 t_eval=t)
I = result.y[0]
t = result.t
I_ex = exact_solution_rl(V, R, L, t)


plt.plot(t,I, label="Runge-Kutta Method")
plt.plot(t, I_ex,'--', label="Exact Solution")
plt.title("?")
plt.xlabel("Time(s)")
plt.ylabel("Current")
plt.legend()
plt.show()