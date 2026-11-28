import matplotlib.pyplot as plt
import numpy as np

hours = np.arange(1, 25, 1)
battery = [79,79,78,78,78,77,77,76,76,79,80,80,80,
           80,79,79,75,62,43,24,10,40,79,80]
time = np.arange(0, 24.1, 0.1)
charge = np.interp(time, hours, battery)

plt.plot(time, charge)
plt.title('Laptop battery in 24 hours')
plt.xlabel('time (hour)')
plt.ylabel('battery (%)')
plt.xlim(0, 24)
plt.ylim(0, 100)
plt.grid()
plt.show()