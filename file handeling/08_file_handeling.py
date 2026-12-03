with open("big.txt", "r") as f :
    cluch_list = 10
    while len(f.read(cluch_list))>0:
        print(f.read(cluch_list), end="")
        f.read(cluch_list)