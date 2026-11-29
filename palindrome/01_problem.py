def palindrome(text):
    if len(text)<=1:
        print("Palindrome")
        return
    else:
        if text[0]==text[-1]:

            palindrome(text[1:-1])
        else:
            
            print("not palindrome")
            return



        
a = "madaam"
palindrome(a)
