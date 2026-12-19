surname = "Каськов"
vowels = set("аеёиоуыэюяАЕЁИОУЫЭЮЯ")
vowel_count = sum(1 for ch in surname if ch in vowels)
result = (vowel_count * 15) % 17

print(f"Фамилия: {surname}")
print(f"Количество гласных: {vowel_count}")
print(f"({vowel_count} * 15) % 17 = {result}")
