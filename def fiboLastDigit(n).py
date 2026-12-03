def fiboLastDigit(n):
    a,b = 0,1
    for i in range(n):
        a,b = b,(a+b)%10
    print(a)

n = int(input())
fiboLastDigit(n)