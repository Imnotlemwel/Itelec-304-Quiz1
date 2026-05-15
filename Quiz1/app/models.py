from django.db import models

class Account(models.Model):
    name = models.CharField(max_length=100)
    _balance = models.FloatField(default=0.0)

    # 1. Instance Method
    def display_info(self):
        return f"Account of {self.name} has balance {self.get_balance()}"

    # 2. Behavior Methods
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            self.save() 
            print(f"Successfully deposited {amount}.")
        else:
            print("Invalid deposit amount! Amount must be greater than 0.")

    def withdraw(self, amount):
        if amount <= self._balance:
            self._balance -= amount
            self.save() 
            print(f"Successfully withdrew {amount}.")
        else:
            print("Insufficient balance! Withdraw failed.")

    # 3. Getter and Setter
    def get_balance(self):
        return self._balance

    def set_balance(self, amount):
        if amount >= 0:
            self._balance = amount
            self.save()
        else:
            print("Setter Error: Balance cannot be negative!")

    def __str__(self):
        return self.name