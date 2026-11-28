import matplotlib.pyplot as plt

hours = [8,10,12,14,16,18]

living_room = [20,21,23,22,20,21]
bedroom = [22,22,23,25,24,23]
outside = [11,16,18,19,18,13]

plt.plot(hours, living_room, marker='o', label='living room')
plt.plot(hours, bedroom, marker='s', label='bedroom')
plt.plot(hours, outside, marker='^', label='outside')

plt.title('house temperature')
plt.xlabel('hour')
plt.ylabel('temperature (c)')
plt.legend()
plt.grid()
plt.show()
