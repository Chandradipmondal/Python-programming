for n in range(50):
    is_prime =True
    if n <=1 :
        print(end="")
    elif n==2:
        print(n,end =" ")
    else:
        for i in range(2,n):
            if n%i==0:
                is_prime=False
                break
            else:
                is_prime =True
        if is_prime:
            print(n,end=" ")