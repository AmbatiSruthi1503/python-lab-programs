vowels="aeiouAEIOU"
word=input(" Enter a word: ")
flag=0 
for char in word: 
    if char in vowels: 
        flag=1
        a=char
        break
if(flag == 1):   
    print("Given string contains vowel:",a)     
else:
    print("Given string not contains any vowel ")    

