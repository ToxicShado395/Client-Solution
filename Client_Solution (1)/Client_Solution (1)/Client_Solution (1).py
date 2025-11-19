#Creating the variables to ask how many d/s and mos there are

DS = int(input("How many D/S do you have? "))
MOS = int(input("How many MOS do you have? "))
   
#Making an If statment to make sure that there are no more than 6 Devices for either MOS or D/S
if MOS > 6 or DS > 6:
     print("Maximum ammount of devices is 6")
#If the MOS and D/S are under 6 then this will run instead
elif MOS <= 6 and DS <= 6:
    
#Declaring all the different variables to use them in the script
        n = 0
        ds_mos = []
        list_length = DS + MOS
        Close = "Closed"
# A For Loop to Create the list of all the MOS an D/S and label them as closed until further notice.
        for i in range(list_length):
            Number = n = n+1
            ds_mos.append(Number)
            ds_mos.append(Close)
else:
        print("The Number of MOS or D/S Should 6 or lower, No more")
m = -1
l = ["One", "Two", "Three", "Four", "Five", "Six"]
k = -1 
j = -1
MOS_length = MOS
DS_length = DS
# Another For loop this time to make sure that each device is on, For the actual system this will need to be changed to actually check
#if the device is on, the programme shuts if the user says no because the rest of the programme is obsolete if all devices aren't on
for i in range(DS_length):
        m = m+2
        k= k+1
        choice = input("Is D/S "+l[k]+" on? ")
        if choice == "yes":
            ds_mos[m] = "Open"
        elif choice == "no":
            print("ok")
            exit()
        else:
            print("Either yes or no answer")
#Duplicated the For loop to get a better user experince to ask them specificlly is MOS or is D/S on instead of is device on for all of them            
for i in range(MOS_length):
        m = m+2
        j= j+1
        choice = input("Is MOS "+l[j]+" on? ")
        if choice == "yes":
            ds_mos[m] = "Open"
        elif choice == "no":
            print("ok")
            exit()
        else:
            print("Either yes or no answer")
#Another For loop that checks each part of the list that can be set to open is, if it is then it will
#Pass through the gate
l = -1
for i in range(list_length):        
        l = l+2
        if ds_mos[m] == "Open":
            continue;
        elif ds_mos[m] == "Closed":
            print("Oh")  
            
print("One More Step")
#The First And Gate has been Completed now time for the second gate
#Like when we did the for loop to check if the devices where on we can not connect to actual devices so it will need to be changed before it goes to the system
             
is_it_on = input("Is the ECO Control Inhibit Command on? ")
if is_it_on == "yes":
    print("All is done")
elif is_it_on == "no":
   print("Try again Later")
   
#Then the program will continue on past the flowchart i've been given
#Also If needed i can do data validation to stop some logical errors
#Any feedback is appricated

        
       

        
        

 
            
   
   
            