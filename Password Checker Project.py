#Password Checker Project - Personal Projects.

#while loop for the reptitions of the questions about the password
while(True):
    
    #Asking user to enter a user password
    password = input("Please enter the desired password: ")
    
    #Missing list is for all condition to be stored in list and returning the missing statement.
    missing = []

    #length condition asking if the password is greater or less than 8 characters
    if len(password) < 8:
    
        missing.append("Need to have 8 more characters. ")
    
    #if there are numbers condition asking if the password has numbers
    if not any(z.isdigit() for z in password):
    
        missing.append("Must included numbers in password")
    
    #if there are captial letters condition asking if the password has captial letters.
    if not any(z.isupper() for z in password):
    
        missing.append("Must included captial letters")
    
    #if the missing statement are true this will help return the missing statement indicate the user for to try again.
    if missing:
    
        print("Missing These: ", ", ".join(missing))
        print("Please try again")
    
    #if the password is great then it will stop and return proper great password statement.
    else:
        print("Great Password")
        break
