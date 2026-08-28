import array
n=int(input())
arr=                                                                                                                                array.array('i')
print("enter the element:")
for i in range(n):
    arr.append(int(input()))
    def array_sum(arr,n):
        if n==0:
            return 0
        return arr[n-1]+array_sum(arr,n-1)
print("sum if all elements =",array_sum(arr,n))