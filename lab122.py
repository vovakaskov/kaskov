def count_vowels(words):
    """
    Для каждого слова считает количество гласных букв.
    Возвращает словарь {слово: количество_гласных}.
    Слова с 0 гласных исключаются.
    """
    vowels = set("аеёиоуыэюяaeiouy")  

    result = {}
    for word in words:
        count = sum(1 for ch in word.lower() if ch in vowels)
        if count > 0:                
            result[word] = count
    return result


words = ["кот", "дом", "стол", "ритм", "ёж", "Python", "sky", "молоко"]
print(count_vowels(words))
