#CALCULATOR BY OOPS
class calculator:
    def __init__(self,a,b):
        self.num=a
        self.bal=b
    def add(self):
        return (self.num+self.bal)
    def sub(self):
        return (self.num-self.bal)
    def multiply(self):
        return (self.num*self.bal)
    def div(self):
        return (self.num/self.bal)
x=int(input('first num:'))
y=int(input('second num:'))
c1=calculator(x,y)
while True:
    print('''
          '1':add
          '2':sub
          '3':mul
          '4':div
          ''')
    choice=input('a num between 1-5')
    if choice=='1':
        print('Addition is:',c1.add())
    elif choice=='2':
        print('Subtraction is :',c1.sub())
    elif choice=='3':
        print('Multiplication is:',c1.multiply())
    elif choice=='4':
        print('Division is:',c1.div())
    else:
        break
print(c1.add())
print(c1.sub())
print(c1.multiply())
print(c1.div())



