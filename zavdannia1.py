# Завдання: Середній бал студента
prizvyshche = input("Введіть прізвище студента: ")
ocinka1 = float(input("Введіть першу оцінку: "))
ocinka2 = float(input("Введіть другу оцінку: "))
ocinka3 = float(input("Введіть третю оцінку: "))

serednii_bal = (ocinka1 + ocinka2 + ocinka3) / 3

with open("rezultat.txt", "w", encoding="utf-8") as file:
    file.write("Середній бал студента\n")
    file.write(f"Прізвище студента: {prizvyshche}\n")
    file.write(f"Оцінка 1: {ocinka1}\n")
    file.write(f"Оцінка 2: {ocinka2}\n")
    file.write(f"Оцінка 3: {ocinka3}\n")
    file.write(f"Середній бал: {serednii_bal:.2f}\n")

print("Результат записано у файл rezultat.txt")
