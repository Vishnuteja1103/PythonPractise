#what is palindrome ? palindrome if a string is reversed and stil if it was same and then ut is called palindrome 

str = input("enter the string:")
pa = str[::-1]
if pa == str:
    print("it is a palindeome")
else:
    print("it is not a palindeome")
