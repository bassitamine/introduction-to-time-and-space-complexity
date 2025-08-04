def fun1(n):
    return n*(n+1)/2

print(fun1(10))

def fun2(n):
    sum = 0
    for i in range(1, n+1):
        sum += i
    return sum

print(fun2(10))

def fun3(n):
    sum1 = 0

    for i in range(1, n+1):
        for j in range(1, n+1):
         sum1 += i + j
    return sum1

print(fun3(10))
