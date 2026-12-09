from storage  import load_expenses , save_expenses

CATEGORIES = ["Еда", "Транспорт", "Дом", "Развлечения", "Другое"]
def read_amount():
    while True:
        user_input = input("Сумма: ").strip()
        try:
            amount = float(user_input)
        except ValueError:
            print("Введите число, например 100")
            continue

        if amount > 0:
            return amount

        print("Сумма должна быть больше нуля")


def add_expense(expenses):
    print("Выбери категорию:")
    for category in CATEGORIES:
        print("-", category)

    while True:
        category = input("Категория: ").strip()
        if category in CATEGORIES:
            break
        print("Такой категории нет")

    amount = read_amount()
    expense_date = input("Дата, например 2026-06-12: ").strip()
    comment = input("Комментарий к расходам: ").strip()
    if comment == "":
        comment = "Без комментариев"

    expense = {
        "date": expense_date,
        "category": category,
        "amount": amount,
        "comment": comment
    }

    expenses.append(expense)
    print("Расход добавлен")


def show_expenses(expenses):
    if len(expenses) == 0:
        print("Расходов пока нет")
        return

    for index in range(len(expenses)):
        expense = expenses[index]
        print(
            index + 1,
            expense["date"],
            expense["category"],
            expense["amount"],
            expense["comment"]
        )


def show_totals(expenses):
    if len(expenses) == 0:
        print("Расходов пока нет")
        return

    totals = {}
    for expense in expenses:
        category = expense["category"]
        if category not in totals:
            totals[category] = 0
        totals[category] = totals[category] + expense["amount"]

    for category in totals:
        print(category, "—", totals[category])


def show_most_expensive(expenses):
    if len(expenses) == 0:
        print("Расходов пока нет")
        return

    most_expensive = expenses[0]
    for expense in expenses:
        if expense["amount"] > most_expensive["amount"]:
            most_expensive = expense

    print(
        "Самая дорогая трата:",
        most_expensive["amount"],
        most_expensive["category"]
    )


def delete_expense(expenses):
    if len(expenses) == 0:
        print("Удалять пока нечего")
        return

    show_expenses(expenses)
    try:
        number = int(input("Номер для удаления: "))
    except ValueError:
        print("Введите целый номер")
        return

    if number < 1 or number > len(expenses):
        print("Такого номера нет")
        return

    removed_expense = expenses.pop(number - 1)
    print(
        "Удалён расход:",
        removed_expense["category"],
        removed_expense["amount"]
    )


def main():
    expenses = load_expenses()

    while True:
        print("Учёт расходов")
        print("1. Добавить расход")
        print("2. Показать расходы")
        print("3. Итог по категориям")
        print("4. Самая дорогая трата")
        print("5. Удалить расход")
        print("6. Выход")

        choice = input("Выбери пункт: ").strip()

        if choice == "1":
            add_expense(expenses)
            save_expenses(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_totals(expenses)
        elif choice == "4":
            show_most_expensive(expenses)
        elif choice == "5":
            delete_expense(expenses)
            save_expenses(expenses)
        elif choice == "6":
            print("Программа завершена")
            break
        else:
            print("Выбери номер от 1 до 6")


main()
