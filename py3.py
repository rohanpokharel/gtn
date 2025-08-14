import numpy as np
print(np.arange(0,50,2))
#linspace
print(np.zeros((2,3)))
print(np.ones((2,3)))
a = np.array([1,2,3,4,5])
print(np.sum(a))
print(np.mean(a))
print(np.std(a))
print(np.max(a))
print(np.min(a))
print(np.argmax(a))
print(np.argmin(a))
print(np.eye(3,2))  #identity matrix
b = np.array([4,2,9,1,10,3])
print(np.sort(b))
c = np.array([1,1,1,2,3,2,5,4,10,9,10,7,7])
print(np.unique(c))
d = np.array([[2,3],[1,4],[3,9]])
print(np.transpose(d))
#linspace
print(np.linspace(1,10,3))