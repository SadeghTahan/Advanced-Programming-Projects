import numpy as np
import matplotlib.pyplot as plt

categories = ['Sleep', 'Study', 'Exercise',
              'Nutrition', 'Mood', 'Productivity']
values = np.array([5, 8, 4, 6, 7, 8])
angles = np.linspace(0, 2*np.pi, len(categories), endpoint=False)
values = np.append(values, values[0])
angles = np.append(angles, angles[0])

ax = plt.subplot(111, polar=True)
ax.plot(angles, values, marker='o')
ax.fill(angles, values, alpha=0.25)
ax.set_xticks(angles[:-1])
ax.set_xticklabels(categories)
ax.set_ylim(0, 10)

plt.title('Daily Life Evaluation')
plt.show()