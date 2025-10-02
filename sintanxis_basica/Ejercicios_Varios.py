#while True:
 #   number=int(input('Enter a number, please. \n'))

  #  if number % 2==0:
   #     print(f'the number {number} entered is ever')
    #else:
     #   print(f'The number {number} entered is odd')






# userDefault='admin'
# passwordDefault='1234'

# user=input('Enter your user: \n')
# password=input('Enter your password: \n')


# if user==userDefault and password==passwordDefault:
#     print('You are allowed to come to the system')
# else:
#     print('Your are not user of the system')





# repository = list()
# ramdomNumber=int(input('Enter a number please \n'))
# for i in range(ramdomNumber):
#     repository.append[i]

#     for i in repository:
#         sum=sum+i

#     print(f'the total sum is| {sum}')






# balance = 1000
# choice = int(input('1>deposit\n2>withdraw\n3>check balance\n4>exit\n'))
# money = 0

# while True:
#     if choice == 1:
#         money = int(input('enter the amount to deposit\n'))
#         balance = balance + money

#     elif choice == 2:
#         money = int(input('Enter the amount to withdraw\n'))
#         if balance >= money:
#             balance = balance - money
#             print('Take your money...')
#         else:
#             print('Insufficient funds')

#     elif choice == 3:
#         print(f'you balance is {balance}')

#     elif choice == 4:
#         break

#     else:
#         print('invalid option')

#     choice = int(input('1>deposit\n2>withdraw\n3>check balance\n4>exit\n'))
#     choice=int(choice)

 



# class Students:
#     def __init__(self,name,course='AI'):
#         print('el estudiante a sido registrado.....')
#         self.name=name
#         self.course=course
#     def dataStudent(self):
#         print(f'el nombre del estudiante es {self.name} y su curso es {self.course}')
#         return

# Students1=Students('jeisson')
# Students2=Students('maria','SD')    

# Students1.dataStudent()
# Students2.dataStudent()




# class Students:
#     def __init__(self,name,course='AI'):
#         print('el estudiante a sido registrado.....')
#         self.name=name
#         self.course=course
#     def dataStudent(self,Status=' No active'):
#         print(f'el nombre del estudiante es {self.name} y su curso es {self.course}')
#         return

# Students1=Students('jeisson')
# Students2=Students('maria','SD')    

# Students1.dataStudent()
# Students2.dataStudent()




class CuentaBancariaBancoPichincha:
    def __init__(self, name, balance=1000):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            print('Take your money...')
        else:
            print('Insufficient funds')

    def check_balance(self):
        print(f'{self.name}, your balance is {self.balance}')



name = input('Enter your name:\n')
cuenta = CuentaBancariaBancoPichincha(name)

choice = int(input('1>deposit\n2>withdraw\n3>check balance\n4>exit\n'))

while True:
    if choice == 1:
        money = int(input('enter the amount to deposit\n'))
        cuenta.deposit(money)

    elif choice == 2:
        money = int(input('Enter the amount to withdraw\n'))
        cuenta.withdraw(money)

    elif choice == 3:
        cuenta.check_balance()

    elif choice == 4:
        break

    else:
        print('invalid option')

    choice = int(input('1>deposit\n2>withdraw\n3>check balance\n4>exit\n'))


