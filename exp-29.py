def check(str1, str2):
    count=0
    i=j=0
    while(i<len(str1) and j<len(str2)):
        if(str1[i]!=str2[j]):
            count=count+1
            if(len(str1)>len(str2)):
                i=i+1
            elif(len(str1)==len(str2)):
                pass
            else:
                j=j+1
        if(count>1):
            return False
        i=i+1
        j=j+1
    if(count<2):
        return True


str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

if check(str1, str2):
    print("Strings are nearly equal.")
else:
    print("Strings are not equal.")









