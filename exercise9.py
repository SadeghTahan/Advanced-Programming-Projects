import numpy as np
import matplotlib.pyplot as plt

expenses = ['Food', 'Transport', 'Shopping', 'Entertainment']

money = np.array([3200000, 5500000, 3100000, 2250000])

plt.pie(money, labels=expenses, autopct='%1.1f%%')

plt.title('Monthly Expenses Distribution')

plt.show()