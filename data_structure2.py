"""
letters = ['a', 'b','c']
print (list(enumerate(letters, start= 1)))
for index, value in enumerate(letters):
    print(index, value)

    
for l in reversed(letters):
    print(l)


letters = ['a', 'b','c']
numbers = [1,2,3]
#print(list(zip(letters, numbers)))

for l, n in zip(letters, numbers):
    print(l, n)



letters = ['a', 'b','c', ]
print(list(filter(None, letters)))

items = ['sql', '123', 'python', '421']
print(list(filter(str.isalpha, letters)))


add = lambda x, y: x + y
print(add(2,1))




prices = ['$12.50', '$50', '$102.50']

print(list(map(lambda p: float(p.replace('$', '')), prices)))



students = [['Maria', 85],
            ['Kumar', 90],
            ['Max', 60]]

print(list(filter(lambda row: row[0].startswith('M'), students)))

"""

#===========================
# List Comprehension 
#===========================

#Data transformation + Loop + Filter


domains = [ 'www.google.com', 'openai.com', 'localhost', 'WWW.DATAWITHBARAA.COM']

Cleaned = [
    d.lower().replace('www', '')
    for d in domains
    if '.' in d
]
print(Cleaned)
