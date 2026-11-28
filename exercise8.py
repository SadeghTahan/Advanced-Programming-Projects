import numpy as np
import matplotlib.pyplot as plt

apps = ['youtube', 'chrome', 'massages', 'instagram', 'chatgpt', 'other']
time = [2.55, 2.25, 0.25, 1.25, 1.75, 0.5]

plt.pie(time, labels = apps, autopct='%1.1f%%')
plt.title('Time Spent on Apps')
plt.show()