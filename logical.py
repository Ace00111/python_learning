#print(bool(123))
#print(bool())
#parraphrase
#print(10!=10)
"""domain = "gmail.com"
banned_domain = ["spam.com"," yahoo.com", "outlook.com"]
print(domain not in banned_domain)"""

"""x = ["a", "b", "c"]
y = ["a", "b", "c"]

print(x==y)
print (x is y)

name = "Ace"
age = 14

print (name != "")
print (age >= 16)


password = "aewrwwce"
print(len(password) >= 8 and " " not in password )


email = ""
print(email != "" and "@" in email and email.endswith(".com"))


name = "acepop"
print(len(name) >= 5 and name != None and type(name) == str )


user = "admin" , "@gmail.com"
user_role = ["admin", "Moderator"]
banned_user = ["just users", "spectator"]
verified_domain = "gmail.com"
banned_domain = ["spam.com"," yahoo.com", "outlook.com"]
print(user not in banned_user or not banned_domain )



score =int(input ("your score:"))
submitted_project = True
if score >=90:
    if submitted_project:
        print("A+")
    else:
        print("A")
elif score >=80:
    print("B")
elif score >=70:
    print("C")
elif score >=60:
    print("D")
elif score >=50:
    print("E")
else: 
    print("F")

match 
 case 
 """ 

Email = input("Input Email:").strip().lower()
#prefixes = (int or str)
requirements = {"@", ".", "com"}



if all(req in Email for req in requirements) and Email[0].isalnum() and Email[-1].isalnum() and Email != "" and len(Email) <= 254:
    print("Valid Email")
else:
    print("Invalid Email")


Password = input("Enter Password: ").strip()
if Password == "":
    print("Must not be Empty")
if len(Password) <= 8:
    print("not long enough")
if any(char.isupper() for char in Password) and any(char.islower() for char in Password):
    print("needs to contain")
if Password == Email:
    print("Must not be same as the email")
if Password[0].isalnum() and Password[-1].isalnum():
    print("Must start and end with a letter or digit")
