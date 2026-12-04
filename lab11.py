from collections import defaultdict


def word_count(s: str) -> dict:
    words = s.split()            # O(n)
    freq = defaultdict(int)      # O(1)
    for w in words:              # O(k), k — число слов
        freq[w] += 1             # O(1) в среднем (хеширование слова O(len(w)))
    return dict(freq)


if __name__ == "__main__":
    s = "the cat and the dog and the bird"
    print(word_count(s))
    # {'the': 3, 'cat': 1, 'and': 2, 'dog': 1, 'bird': 1}
