import numpy as np
import matplotlib.pyplot as plt

activities = ['Sleep', 'University', 'Study', 'Free Time']

hours = np.array([6, 11, 3, 4])

plt.pie(hours, labels=activities, autopct='%1.1f%%')

plt.title('Daily Time Distribution')

plt.show()