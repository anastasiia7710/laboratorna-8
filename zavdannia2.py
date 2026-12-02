# Завдання: Середній бал студента (читання даних із файлу)
with open("rezultat.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

# 2. Структура файла (як у завданні 1):
# lines[0] - заголовок
# lines[1] - Прізвище студента
# lines[2] - Оцінка 1
# lines[3] - Оцінка 2
# lines[4] - Оцінка 3
# lines[5] - Середній бал

prizvyshche = lines[1].split(":", 1)[1].strip()
ocinka1 = float(lines[2].split(":", 1)[1].strip())
ocinka2 = float(lines[3].split(":", 1)[1].strip())
ocinka3 = float(lines[4].split(":", 1)[1].strip())

serednii_bal = (ocinka1 + ocinka2 + ocinka3) / 3

print("Дані, зчитані з файла rezultat.txt:")
print(f"Прізвище студента: {prizvyshche}")
print(f"Оцінка 1: {ocinka1}")
print(f"Оцінка 2: {ocinka2}")
print(f"Оцінка 3: {ocinka3}")
print(f"\nСередній бал (обчислений повторно): {serednii_bal:.2f}")
