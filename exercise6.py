import numpy as np
import matplotlib.pyplot as plt

time = np.arange(8, 23, 2)
cigarettes = np.array([2, 1, 3, 2, 1, 3, 2, 2])

plt.bar(time, cigarettes)
plt.title('Daily Cigarette Consumption')
plt.xlabel('Time (Hour)')
plt.ylabel('Number of Cigarettes')
plt.xticks(time)
plt.yticks(np.arange(0, 5, 1))
plt.grid()
plt.show()