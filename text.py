def balls(n):
    spis = []
    N = n
    for i in range(1,int(n**0.5)+1):
        if n%i == 0:
            spis.append(i)
            spis.append(n//i)
    return spis
print(sorted(balls(1106)))
