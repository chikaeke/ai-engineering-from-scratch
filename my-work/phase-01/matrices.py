# def dot(a,b):
#     total = 0
#     for x,y in zip(a,b):
#         total = total + x*y
#     return total
# def layer(W,X,b):
#     output = []
#     for row,bias in zip(W,b):
#         number = dot(row,X) + bias
#         relu = max(0,number)
#         output.append(relu)
#     return output

import numpy as np

W = [[1, 2], [1, -3]]
X = [2, 1]
b = [1, -2]

# print(layer(W, X, b))
W2 = np.array(W)
X2 = np.array(X)
b2 = np.array(b)
print(np.maximum(0,W2 @ X2 + b2))