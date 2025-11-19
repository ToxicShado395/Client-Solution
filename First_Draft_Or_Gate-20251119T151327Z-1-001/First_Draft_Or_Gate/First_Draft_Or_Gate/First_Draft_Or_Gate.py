#Creating the variables to ask how many Keys there are

Key = int(input("How many Keys do you have?"))

   
#Making an If statment to make sure that there are no more than 6 Devices for either MOS or D/S
if Key > 6:
     print("Maximum ammount of devices is 6")
#If the MOS and D/S are under 6 then this will run instead
elif Key <= 6:
    
#Declaring all the different variables to use them in the script
        n = 0
        ds_mos = []
        list_length = Key
        Out = "out"
# A For Loop to Create the list of all the Keys and label them as Out until further notice.
        for i in range(list_length):
            Number = n = n+1
            ds_mos.append(Number)
            ds_mos.append(Out)
else:
        print("The Number of Keys Should 6 or lower, No more")
m = -1
l = ["One", "Two", "Three", "Four", "Five", "Six"]
k = -1

# Another For loop this time to make sure that each key is out, For the actual system this will need to be changed to actually check
#if the keys is our
for i in range(list_length):
        m = m+2
        k= k+1
        choice = input("Is key "+l[k]+" out? ")
        if choice == "yes":
            ds_mos[m] = "out"
        elif choice == "no":
            ds_mos[m] = "in"
        else:
            print("Either yes or no answer")          
#If statment that checks if the word out is present within the list if it is it means that the Or Gate will be able to run if not it will display the end message
j = -1
m = -1
if Out in ds_mos:
        for i in range(list_length):        
                j = j+1
                m = m+2
                if ds_mos[m] == "out":
                    print("Key "+l[j]+" Will be Secured as the key isn't in the lock")
                elif ds_mos[m] == "in":
                    print("Key "+l[j]+ " will be secured however the key is still in the lock")
else:
    print("None of these will be secured as all the keys are still in the lock")


