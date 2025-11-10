import numpy as np
my_array = np.array([1,2,3,4,5])
my_array *= 10
print(my_array)
print(np.shape(my_array))
n1 = np.full(5,6)
print(n1)
#mul dim
n2 = np.full((2,10),6)
print(n2)
n3 = np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(n3)
n4 = np.arange(2,10,5)
print(n4)
print(my_array[::-1])