import random


with open('sowpods.txt', 'r') as f:
    words = [line.strip().upper() for line in f]
word_comp = random.choice(words)
print(word_comp)

gap_comp = ['_'] * len(word_comp)

answer = ''


while answer != word_comp:
    print(' '.join(gap_comp))
    char = input('Enter char: ').upper()

    for i in range(len(word_comp)):
        if word_comp[i] == char:
            gap_comp[i] = char


    if '_' not in gap_comp:
        print('Congratulations!')
        break

print('Word was:', word_comp)
