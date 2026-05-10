def reverse_num(n,rev=0,dig=0):
    if n==0:
        return rev
    dig=n%10
    rev=rev*10+dig
    return reverse_num(n//10,rev)
print(reverse_num(123))