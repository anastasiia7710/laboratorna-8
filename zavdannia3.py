# Журнал відвідування занять
with open("zhurnal.txt", "a", encoding="utf-8") as file:
    while True:
        data = input("Введіть дату (наприклад, 02.12.2026): ").strip()
        student = input("Введіть прізвище та ім'я студента: ").strip()
        predmet = input("Введіть назву предмета: ").strip()
        status = input("Введіть статус відвідування (присутній/відсутній): ").strip()
        file.write(f"{data};{student};{predmet};{status}\n")
        shche = input("Додати ще один запис? (так/ні): ").strip().lower()
        if shche == "ні":
            break

print("\nЖурнал відвідування занять:")

with open("zhurnal.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()
for line in lines:
    print(line.strip())
