
class Account():
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname
        self.incomes = []
        self.expenses = []
    def total_income(self):
        return sum(i[1] for i in self.incomes)

    def total_expense(self):
        return sum(i[1] for i in self.expenses)
    def add_income(self, description, amount):
        self.incomes.append((description, amount))
    def add_expense(self, description, amount):
        self.expenses.append((description, amount))
    def account_balance(self):
        sum_income = sum(i[1] for i in self.incomes)
        sum_expense = sum(e[1] for e in self.expenses)
        return (sum_income, sum_expense, sum_income - sum_expense)
    
    def account_info(self):
        income = self.account_balance()[0]
        expense = self.account_balance()[1]
        total = self.account_balance()[2]
        str_income = "$" + str(income)
        str_expense = "-$" + str(expense)
        str_total = "$" + str(total)
        print('='*40)
        print("Account Statement")
        print()
        print(f'Name: {self.firstname} {self.lastname}')
        
        print('-'*40)
        print(f'{"DESCRIPTION":^30} {"AMOUNT":^10}')
        print('-'*40)
        print(f'{"Income":^30} {str_income:^10}')
        print(f'{"Expense":^30} {str_expense:^10}')
        print('-'*40)
        print(f'{"Total":^30} {str_total:^10}')
        print('='*40)
        print()
        
a1 = Account("Jack", "Chen")
a1.add_income("Salary", 10000)
a1.add_expense("Food", 100)
a1.add_expense("Fare", 12)
a1.add_expense("Fare", 15)
a1.account_info()

a1 = Account("Tom", "Lee")
a1.add_income("Salary", 20000)
a1.add_expense("Food", 300)
a1.add_expense("Fare", 22)
a1.add_expense("Fare", 18)
a1.account_info()
