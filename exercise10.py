import numpy as np
import matplotlib.pyplot as plt

skills = ['Python', 'Electrical', 'English', 'Math',
          'Communication', 'Problem Solving']
values = np.array([7, 8, 4, 6, 5, 8])
angles = np.linspace(0, 2*np.pi, len(skills), endpoint=False)
values = np.append(values, values[0])
angles = np.append(angles, angles[0])

ax = plt.subplot(111, polar=True)
ax.plot(angles, values, marker='o')
ax.fill(angles, values, alpha=0.25)
ax.set_xticks(angles[:-1])
ax.set_xticklabels(skills)
ax.set_ylim(0, 10)

plt.title('Personal Skills')
plt.show()