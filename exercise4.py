import numpy as np
import matplotlib.pyplot as plt

days = np.arange(1, 8)
steps = np.array([3200, 5400, 7200, 4800, 9100, 6200, 3800])

plt.bar(days, steps)
plt.title('Daily Steps During a Week')
plt.xlabel('Day')
plt.ylabel('Number of Steps')
plt.xticks(days, ['Sat', 'Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri'])
plt.grid()
plt.show()