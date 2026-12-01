#функция нахождения индексов вхождения подстроки
def find_all(s, sub):
    result = []
    start = 0
    pos = s.find(sub, start)
    while pos != -1:
        result.append(pos)
        start = pos + 1
        pos = s.find(sub, start)

    return result

print(find_all('ababcabc', 'abc'))

# O(n) = 3 (общее кол-во операций)