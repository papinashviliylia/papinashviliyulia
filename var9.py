surname = 'Папинашвили'
var = (len(surname) * 15) % 17
print(var)

#вариант без ИИ
s = input('введите строку:')
s = s.lower()

letters = {}

for letter in s:
    if letter.isalpha():
        if letter in letters:
            letters[letter] += 1
        else:
            letters[letter] = 1

result = []

for letter in letters:
    if letters[letter] == 2:
        result.append(letter)

print(result)


#Второй вариант решения с ИИ(запрос на использование библиотек или методов словарей в решении задачи) ИИ: ChatGPT на ios, уверена в решении, так как просто сравнивала ответ этого кода с выводом моего кода.

from collections import Counter

s = input('введите строку:')
s = s.lower()
if s.isalpha():
    c = Counter(s)

result = []
for letter in c:
    if c[letter] == 2:
        result.append(letter)

print(result)

