# def dot(a, b):
#     total = 0
#     for x, y in zip(a, b):
#         total = total + x * y
#     return total
# # a = [5, 1]
# # b = [4, 1]
# # c = [1, 5]
# # print(dot(b,c))

# def magnitude(a):
#     total1 = 0
#     for x in a:
#         total1 = total1 + x**2
#     return total1 ** 0.5 
# # a = [5,1]
# # print(magnitude(a))

# def cosine(a,b):
#     return dot(a,b) / (magnitude(a) * magnitude(b)) 
# a = [5, 1]
# b = [4, 1]
# c = [1, 5]
# print(magnitude([3, 4]))
# print(cosine(a, b))
# print(cosine(b,c))
# print(cosine([3, 4], [6, 8]))
def dot(a,b):
    total = 0
    for x,y in zip(a,b):
        total = total + (x*y)
    return total
def magnitude(a):
    total = 0
    for x in a:
        total = total + (x**2)
    return total ** 0.5
def cosine(a,b):
    return dot(a,b) / (magnitude(a) * magnitude(b))

a = [5,1]
b = [4,1]
c = [1,5]
movies = [a,b,c]
user = [0,2]
for i in movies:
    print(dot(i,user))
import numpy as np
M = np.array(movies)
u = np.array(user)
print(M @ u)