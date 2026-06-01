str1=str(input("Enter a string1: "))
str2=str(input("Enter a string2: "))
if len(str1)==len(str2):
    print("string with same length")
    for i in range(len(str1)):
        print(str1[i],end="")
        print(str2[i],end="")
else:
    print("string with different length")
        
