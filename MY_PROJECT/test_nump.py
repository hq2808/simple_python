import numpy as np
my_arr = np.array([[1, 2], [3, 4]])
my_new_arr = my_arr.reshape(1, -1)
print(my_new_arr)
