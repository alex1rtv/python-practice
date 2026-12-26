
# Задача 1. Программа спрашивает у пользователя число и выводит, чётное оно
# или нечётное.

num = int(input("Enter a number: "))
if num % 2 == 0:
    print("чётное")
else:
    print("нечётное")

# Задача 2. Дан список [5, 12, 7, 3, 20, 8].
# Найдите сумму всех чисел больше 6 и выведите её. Без встроенной функции sum.

lst = [5, 12, 7, 3, 20, 8]
total = 0
for x in lst:
    if x > 6:
        total += x
print(total)

# Задача 3. Напишите функцию, которая принимает строку и возвращает словарь,
# где ключ это слово, а значение сколько раз оно встретилось.
# Например, для "a b a c b a" результат {"a": 3, "b": 2, "c": 1}.

def make_dict_from_text(s):
    d = {}
    lst = s.split()
    for x in lst:
        d[x] = d.get(x, 0) + 1
    return d

s = "a b a c b a"
print(make_dict_from_text(s))


# Задача 4. Программа читает файл data.txt, где в каждой строке записано число,
# и выводит среднее значение.
# Если файла нет, программа выводит понятное сообщение, а не падает с ошибкой.

try:
    with open("data.txt") as f:
        total, counter = 0.0, 0
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if line == "":
                continue               
            try:
                total += float(line)
                counter += 1
            except ValueError:
                raise ValueError(f"Got text, not a number on line {line_number}")
        if counter == 0:
            raise ValueError("File 'data.txt' is empty")
        print("Average: ", total / counter)   
except FileNotFoundError:
    print("No file 'data.txt'")
except ValueError as e:
    print(e)


# Присылайте код всех четырёх задач сразу, одним сообщением.




