"""


def make_coffe ():
    print("Start the machine")
    print("make cofee")
    print("Add milk and sugar")
    print("Enjoy it")

print("SWake up")
make_coffe()



def Clean_name (name):
    print(name.strip().lower())

Clean_name ("ACE")



#Calculate the total of values
#Using *args - to pass similar values
#Using *kwargs - to pass diferent values
def total (*args):
    print(sum(args))


total (1,4)
total (1,7, 4)


#Function types by purpose

1. Action Function: Designed to perforn an operation in the system instead of returning values.
- Print
- Connect Database
- Send  Emails
- Call Api
 


"""

 #Task: Store application log messages in a file

#def write_log(message):
  #  with open(r"c:\Users\admin\Desktop\python_learning\Function.log", "a") as file:
  #      file.write(message + "\n")
r"""
"""

"""
#write_log("App Started")
write_log("User Logged In")
write_log("App Stopped")


2. Transformation Function: Raw data goes in, gets transformed and returns processed data

3. Validation: Validates a conditio and returns a boolean result ( True or False)

4. Orchestrator Function: Controls program flow by callingother functions in the correct order


FUNCTION STYLING GUIDE
PEP 8 Style code
1. Using snake_case
2. USe clear descriptive function Names
3. Parameter names describes the value
4. Always describe Function using Docstring
5. Replace Prints with Return to send data back to the prgram
6. Don't change paramete value directly, create local variables for any processing.
7. Use data type Hints
8. Explain Args & Return in Docstring
"""