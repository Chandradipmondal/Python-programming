l = [1,2,3,4]
with open('sample.txt', 'w') as f:
    f.write(l)
    #showing error becouse write() argument must be str, not list
    #so for this problem we use serialization and deserialization