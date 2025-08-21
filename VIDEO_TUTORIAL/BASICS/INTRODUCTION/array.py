#create arrays from python lists
#np.array([ele1,el2,ele3])

import numpy as np
arr = np.array([1,2,3,4])
print(arr)

#default value
#np.zeros(shape)
arr1 = np.zeros(4)
print(arr1)

#using ones value
one_arr = np.ones((2,3))
print(one_arr)

#full(shape,value)
filled_arr  = np.full((2,2),7)
print(filled_arr)