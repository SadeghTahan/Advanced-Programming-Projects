import numpy as np
import matplotlib.pyplot as plt

screen_time = np.array([4.60 , 7.55, 4.85, 7.43, 7.78, 8.0, 9.15])
days = np.arange(1, 8)

plt.bar(days, screen_time)

plt.title('Daily Screen Time During a Week')
plt.xlabel('Day')
plt.ylabel('Screen Time (hours)')
plt.xticks(days, ['sat', 'sun', 'mon', 'tue', 'wed', 'thu', 'fri'])
plt.grid()
plt.show()