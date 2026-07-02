dbusername = "satyamyad87@gmail.com"
dbpass =  "ding"

signin_mail = input("Enter ur Mail: ")
signin_pass = input("Enter ur Pass: ")

if(dbusername == signin_mail and dbpass == signin_pass):
    print("YOU CAN LOGIN ")
elif(dbusername != signin_mail and dbpass == signin_pass):
    print("EMAIL WRONG ")
elif(dbusername == signin_mail and dbpass != signin_pass):
    print("PASSWORD WRONG ")
    

else:
    print("WRONG CREDENTIALS")