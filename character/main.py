#Take input of a word
string = input("Enter a word : ")

#Take input of a character
char = input("Enter a character : ")
i = 0
count = 0
#Loop will to find the occurence of character 
while i < len(string): #string operation 

    if(string[i] == char): #Condition 1
        count = count + 1
    i = i + 1

#Display the result 
print("The total number of times ", char,"has occured = ", count)
