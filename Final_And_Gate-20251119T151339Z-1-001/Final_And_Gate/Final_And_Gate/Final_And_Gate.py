#Creating the variables to ask how many Keys there are

Key = int(input("How many Keys do you have? "))

   
#Making an If statment to make sure that there are no more than 6 Devices for either MOS or D/S
if Key > 6:
     print("Maximum ammount of devices is 6")
#If the MOS and D/S are under 6 then this will run instead
elif Key <= 6:
    
#Declaring all the different variables to use them in the script
        n = 0
        key = []
        list_length = Key
        Out = "out"
        In = "in"
# A For Loop to Create the list of all the Keys and label them as In until further notice.
        for i in range(list_length):
            Number = n = n+1
            key.append(Number)
            key.append(In)
else:
        print("The Number of Keys Should 6 or lower, No more")
m = -1
l = ["One", "Two", "Three", "Four", "Five", "Six"]
k = -1

# Another For loop this time to make sure that each key is in, For the actual system this will need to be changed to actually check
#if the keys is in
for i in range(list_length):
        m = m+2
        k= k+1
        choice = input("Is Key "+l[k]+" in? ")
        if choice == "yes":
            key[m] = "in"
        elif choice == "no":
            key[m] = "out"
        else:
            print("Either yes or no answer")          
#An if statement that checks whether out is in the list, this means that the and gate won't be triggered therefore closing the programme as it no longer has a purpose, if the list has out in it
j = -1
m = -1 
if Out in key:
    print("This means that we can go no further, all keys need to be in to continue, better luck next time")
    exit()
else:
    print("You Have Passed The First Checkpoint")
    
#this is a user input that asks if it wants to the security if it says yes then it goes through and if it says no it stops as i can't do anything else
    
pick = input("Do you want to remove the remote security on the locks? ")

if pick == "yes":
    print("Remote Security has been disabled and the lock key mechanism has been command has been activated")
elif pick == "no":
    print("Remote Security hasn't been disabled")  
    exit()
else:
    print("The Answer to the question is either yes or no")
#The programme has completed its orginal objective and has forfilled its purpose
print("Process Complete")
     
