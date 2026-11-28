import numpy as np
import matplotlib.pyplot as plt

features = ['CPU', 'RAM', 'Storage', 'Battery',
            'Portability', 'Display']
values = np.array([7, 4, 8, 7, 9, 6])
angles = np.linspace(0, 2*np.pi, len(features), endpoint=False)
values = np.append(values, values[0])
angles = np.append(angles, angles[0])

ax = plt.subplot(111, polar=True)
ax.plot(angles, values, marker='o')
ax.fill(angles, values, alpha=0.25)
ax.set_xticks(angles[:-1])
ax.set_xticklabels(features)
ax.set_ylim(0, 10)
plt.title('Laptop Performance')
plt.show()