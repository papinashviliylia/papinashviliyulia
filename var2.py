#функция нахождения индексов вхождения подтроки
def find_all(s, sub):
    result = []
    for i in range(len(s) - len(sub) + 1):
        flag = True
        for j in range(len(sub)):
            if s[i + j] != sub[j]:
                flag = False
                break

        if flag:
            result.append(i)

    return result
print(find_all('ababcabc', 'abc'))

#O(n) = 12 