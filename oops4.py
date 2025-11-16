# def sum1(n):
#     if n == 1:
#         return n
#     else:
#         return sum1(n-1) + n
# print(sum1(7))

# def sum2(n):
#     if n == 1:
#         return n
#     else:
#         return sum2(n-1) * n
# print(sum2(7))

# def sum3(n):
#     if n == 0 or n==1:
#         return n
#     else:
#         return sum3(n-1) + sum3(n-2)
# print(sum3(7))

# def sum4(base,power):
#     if power == 1:
#         return base
#     else:
#         return base*sum4(base,power-1)
# print(sum4(7,7))

# def sum5(n):
#     if n == 1:
#         return n
#     else:
#         print(n)
#         return sum5(n-1)
# print(sum5(7))

# def sum6(n,count = 0):
#     if n == count:
#         return count
#     else:
#         print(count)
#         count = count+1
#         return sum6(n,count)
# print(sum6(7))