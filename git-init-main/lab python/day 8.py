
# try:
#     value = int(input("Число: "))
#     result = 100/value
# except ValueError:
#     print ("это не число")       #тема насчет try(моя памятка на всякий)
# except ZeroDivisionError:
#     print("на ноль нельзя делать")
# else:
#     print("Результат:", result)
# finally:
#     print("не делается")




# class InsufficientFundsError(Exception):
#         pass

# def withdraw(balance, amount):
#     if amount > balance:
#         raise InsufficientFundsError(f"Не хватает {amount - balance} ₽")
#     return balance - amount




# class InsufficientFundsError(Exception):
#     pass
# def withdraw (amount , balance):
#     if amount > balance:
#         raise InsufficientFundsError(f"не хватает средств {amount > balance}")
#     return balance - amount

# try:
#     my_balance = int(input("введите сумму которые хотите снять?"))                             #рабочя версия с class.
 #     my_amount = int(input("сколько хотите потратить?"))
#     new_balance = withdraw(my_balance , my_amount)
#     print ("успешно снято со счета", new_balance)


# except InsufficientFundsError as error:
#     print("Ошибка:", error)
# except ValueError:
#     print("Ошибка: нужно ввести число!")






def ask_int(prompt, min_value, max_value):
    while True:                                      
        try:
            number = int(input(prompt))              
        except ValueError:                           
            print("Ошибка: целое число нужно")
            continue                                 

        if min_value <= number <= max_value:         
            return number                           
        
        print(f"Число должно быть от {min_value} до {max_value}.")  
age = ask_int("Введите возраст (1-120): ", 1, 119)   #Канэ Танака (Япония) - 119 лет и 107 дней.
print("Принято:", age)













