# case 1 - if the file is not present
f =  open('sample.txt',"w")     # This(f) is a file handler object and eta ke use kore amra read and write korte pari
f.write("Hello world")
f.close()
#since file is close hence this will be not work
f.write("Hello world")