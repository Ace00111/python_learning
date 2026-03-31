def write_log(message):
    with open(r"c:\Users\admin\Desktop\python_learning\Function.log", "a") as file:  file.write(message + "\n")

def is_valid_email(email):
    return "@" in email and "." in email

def clan_and_Split_email(email):
    email =email.strip().lower()
    username, domain = email.split("@")
    return{
        "Username": username,
        "domain": domain
    }

write_log("App Started")
email= input("Please enter ypur Email")
is_valid_email(email)
if not is_valid_email(email): # Notice the 'not'
    write_log(f"Invalid Email received: {email}")
else:
    clean_email = clan_and_Split_email(email)
    write_log(f"Processed email {clean_email}")
write_log("App Stopped")