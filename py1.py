import matplotlib.pyplot as plt
import numpy as np
xPoints = np.array([0,10,3, 9, 29, 20])
yPoints = np.array([0,500, 5, 7, 505, 600])
font1 = {'color':'blue', 'family': 'times new roman', 'size': 30}
font2 = {'color':'red', 'family': 'seriff', 'size': 20}
plt.subplot(3,2,5)
plt.plot(xPoints, yPoints, mec = 'b', c='g', mfc = 'b', ls = ':', lw = 3) #marker = 'o'
#fmt marker:line:color *:r
plt.subplot(3,2,1)
plt.plot(xPoints, yPoints)
plt.subplot(3,2,2)
plt.plot(xPoints, yPoints)
plt.title("General...", fontdict = font1, loc = 'right')
plt.subplot(3,2,3)
plt.plot(xPoints, yPoints)
plt.subplot(3,2,6)
plt.scatter(xPoints, yPoints, c = 'red')
plt.subplot(3,2,4)
plt.plot(xPoints, yPoints)
plt.title("General...", fontdict = font1, loc = 'right')
plt.xlabel("Quantity...", fontdict = font2, loc = 'left')
plt.ylabel("Price", fontdict = font2, loc = 'bottom')
plt.grid(axis = 'x',lw = 2.5, color= 'r', ls = 'dotted')
plt.suptitle("General Sales...")
plt.show()
#plt.colorbar() to show color map on the side
#cmap = 'viridis'
#s = sizes, alpha = 0.5(transparency)