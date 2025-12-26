def largest(arr):
    maxim=arr[0]
    n=len(arr)
    for i in range(n):
        if arr[i]>maxim:
            maxim=arr[i]
    return maxim
arr=list(map(int,input().split()))
print(largest(arr))