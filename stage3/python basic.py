my_list = [1, 3]
my_tuple = (2, 6, 9)
# a = my_list[0]
# b = my_list[1]
# c = my_tuple[0]
# d = my_tuple[1]
# e = my_tuple[2]
a, b = my_list
c, d, e = my_tuple
print(a, b, c, d, e)

lll = [1, 3, 5, 7, 9, 5, 1, 3]
print(lll)
print(lll[:4])
print(lll[::-1])


my_text = 'my long long long text'
print(my_text[3])
print(len(my_text))
print('index', my_text.index('long'))
print('find', my_text.find('long'))
print('count long', my_text.count('long'))
print('long' in my_text)
print(my_text[:7])
print(my_text.startswith('m'))
print(my_text.endswith('ext'))

msg = 'Hello World'
msg = msg.replace('World', 'Uneverse')
print(msg)

my_string = 'some title text'
list_from_text = my_string.split(' ')
print(list_from_text)

my_string2 = 'some,title,text'
list_from_text = my_string2.split(',')
print(list_from_text)