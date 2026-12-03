big_l = ['hello world\t' for i in range(1000)]
with open('big.txt','w') as f:
    f.writelines(big_l)