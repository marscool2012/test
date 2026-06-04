# names = ['John', 'Tim', 'James', 'Bob', 'Jim', 'Bill']
#
# for name in names:
#     name = name.replace('i', 'I')
#     if name.startswith('J'):
#         print('Mr.', end=' ')
#     print(name)


# persons = {'John': 123, 'Tom': 167, 'James': 234}
# for person in persons:
#     print(f'{person}: {persons[person]}')


text = 'Sed vitae justo malesuada, commodo libero eu, bibendum mauris'

words = text.split()
fin_words = []
for word in words:
    if 'o' in word:
        print(word)
    else:
        fin_words.append(word)
print(' '.join(fin_words))

