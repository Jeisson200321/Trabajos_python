mydicionary = dict()
mydicionary['human'] = 2
mydicionary['mause'] = 4
mydicionary['spider'] = 8

for animal in mydicionary:
    data = mydicionary[animal]
    print(f'the %s has %d' % (animal, data))

# LOOPS

counter = 0
while counter < 10:
    print(counter)
    counter += 1

name = input('enter your name: \n')
print('hello,', name)

mylist = list()
for i in range(100):
    if i % 2 == 0:
        mylist.append(i)
print(mylist)

mylist = [i for i in range(10) if i % 2 == 0]
print(mylist)

mylist = [i + i for i in range(10)]
print(mylist)
print('ok...')

def greetings():
    return f'hello my friend...'

tmp = greetings()
print(tmp)

def greetings2(name='friend'):
    print(f'hello,{name}')
    return

greetings2()


myfixedlist = []
for i in range(10):
    myfixedlist.append(i + 1)  
print('my list:', myfixedlist)


max_value = myfixedlist[0]
for num in myfixedlist:
    if num > max_value:
        max_value = num
print('the maximum number is:', max_value)

while True:
    numbera=int(input('ingrese el primer numero\n'))
    numberb=int(input('ingrese el segundo numero\n'))
    numberb=int(numberb)

    operationType=input('ingrese numeros 1 to 4,\n 1 add')
    if int(operationType)==1:
        result=numbera+numberb

