def countPrimeSetBits(self, left: int, right: int) -> int:
    p=0
    for i in range(left,right+1,1):
        c[i]=bin(i).count(1)
    return c
r=countPrimeSetBits(6,7)
print(r)
