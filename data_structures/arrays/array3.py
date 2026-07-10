# Create a list of all odd numbers between 1 and a max number. 
# Max number is something you need to take from a user using input() function

max_num = int(input("Enter a number:"))
odd_number = []
for i in range (1,max_num):
    if i%2==1:
        odd_number.append(i)
        
print("List off Odd number:", odd_number)


    