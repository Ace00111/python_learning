"""
for item in range (100):
    print(f"Round: {item}")
   
for item in range (0,10,2):
    print(f"Round: {item}")

scores = [10, 20, 40, 70, 90, 36, 40]
total = 0

for score in scores:
    total += score
    print("Current Total:", total)
print("Final Total:", total)



files = ['Report.csv', 'DATA.csv','final.TXT']

for file in files:
#clean first before manipulating
    file = file.strip().lower().replace('.txt', '.csv')
    print(f'Processing {file}')


for number in range(7, 85, 7):
    x = number // 7  
    print(f"7 * {x} = {number}")

for i in range(1, 7):
    stars = "*" * i
    print(f"Round {i}: {stars}")


days = ['Mon', 'Sun', 'Wed','Tue']
weekend = ['Sat', 'Sun']
for day in days:
    if day in weekend:
        continue
    print(F'Workday:{day}' )


#Nested loops
hours = [1,2,3,4,5,6,7,8,9,10,11,12]
minute = [1,2,3,4,5,6,7,8,9,10,11,12]
seconds = [1,2,3,4,5,6,7,8,9,10,11,12]

for h in hours:      # Outer loop
    for m in minute:
         for s in minute:
            print(f'The time is {h}:{m}:{s}')




#While loop

i = 1 # initialization
while i <=5: #Condition
    print(i)
    i +=1 #Update


answer= ""
while answer != "yes":
    answer = input("Do you agree? (yes/no): ")
print('Thank You')



while True:
    answer = input("Do you agree? (yes/no): ")
    if answer == "yes":
        break
print("Thank You")

    """

attempts = 0
while attempts < 3:
    answer = input("Do you agree? (yes/no):")
    if answer == "yes":
        print('Glad we are on the same page')
        break
    attempts += 1
else:
    print("3 strikes you're out")
