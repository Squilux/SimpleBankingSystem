class BankingSystem:
    def __init__(self):
        self.balance = 0
        self.password = None
        self.attempts = 0
        self.locked = False
        self.DepositHistory = []
        self.WithdrawHistory = []
    def register(self):
        self.password = input('Create your pin: ')
        print('Acces granted ')
    def recover(self):
        answer = input('Recover your pin? yes/no ')
        if answer == 'yes':
            self.password = input('Create new pin: ')
            self.attempts = 0
            self.locked = False
            print('Pin recover successful')
    def DepositsHistory(self):
        for operation in self.DepositHistory:
            print(operation)
    def WithdrawsHistory(self):
        for operation in self.WithdrawHistory:
            print(operation)
    def exit(self):
        answer = input('Do you want to exit? yes/no ')
        if answer == 'yes':
            print('Logout successful')
        if answer == 'no':
            print('Continue')
    def deposit(self, amount):
        self.balance += amount
        self.DepositHistory.append(f'Deposit {amount}')
    def withdraw(self, amount):
        self.balance -= amount
        self.WithdrawHistory.append(f'Withdraw {amount}')
    def CheckBalance(self):
        print (self.balance)
    def login(self):
        while self.locked == False:
            pin = input('Enter your pin: ')
            if self.locked:
                print('Account locked')
                return false
            elif pin == self.password:
                    print('Access granted')
                    return True
            else:
                self.attempts += 1
                print('Wrong pin')
                print('Attempts: ', self.attempts)
            if self.attempts >= 3:
                self.locked = True
                print('Access denied')
                self.recover()

user = BankingSystem()
user.register()
if user.login():
    while True:

        answer= input('Choose an operation: Withrdaw/Deposit/Check/History/Exit' )
        if answer == 'withdraw':
            money = int(input('Enter amount to withdraw: '))
            if money > user.balance:
                print('Not enough money')
                answer = input('Do you want to deposit? yes/no ')
                if answer == 'yes':
                    money = int(input('Enter amount to deposit: '))
                    user.deposit(money)

            else:
                user.withdraw(money)
                print('Withdraw successful')

        elif answer == 'deposit':
            while True:
                money = int(input('Enter amount to deposit: '))
                if money < 0:
                    print('You cant deposit that amount')
                    answer = input('Do you want to continue? yes/no ')
                    if answer == 'yes':
                        money = int(input('Enter amount to deposit: '))
                        user.deposit(money)
                    if answer == 'no':
                        answer = input('Choose an operation: Withrdaw/Deposit/Check/History/Exit').lower()
                        break
                else:
                    user.deposit(money)
                    print('Deposit successful')
                    break
        elif answer == 'history':
            answer = input('Choose an operation: Last deposits/Last withdraws').lower()
            if answer == 'last deposits':
                user.DepositsHistory()
            elif answer == 'last withdraws':
                user.WithdrawsHistory()
        elif answer == 'check':
            print('Current balance is: ', user.balance)

        elif answer == 'exit':
            print('Logout successful')
            break