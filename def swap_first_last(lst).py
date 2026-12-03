def swap_first_last(lst):
    if lst:
        lst[0],lst[-1] = lst[-1],lst[0]
    #Sum=sum(lst)
    print(*lst)
    print(sum(lst))

if __name__ == "__main__":
    n = int(input())
    lst = list(map(int, input().split()))
    swap_first_last(lst)