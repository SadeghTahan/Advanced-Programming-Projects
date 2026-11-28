import numpy as np
import matplotlib.pyplot as plt

t = np.arange(0.0, 6.0, 0.01)

system_1 = (1/3 + 1/6 * np.exp(-3*t) + 1/2 * np.cos(t) + 3/2 * np.sin(t))
system_2 = (1 + 3*t)*np.exp(-2*t)
system_3 = -4/3 + 5*np.exp(-2*t) - 11/3*np.exp(-3*t)

plt.plot(t, system_1, label='system 1')
plt.plot(t, system_2, label='system 2')
plt.plot(t, system_3, label='system 3')
plt.title('system responses comparison')
plt.xlabel('time (s)')
plt.ylabel('system response C(t)')
plt.legend()
plt.grid()
plt.show()