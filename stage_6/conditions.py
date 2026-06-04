user_input = input('your number: ')

if user_input.isnumeric():
    user_input = int(user_input)
    if user_input == 1:
        print('One')
    elif user_input == 2:
        print('Two')
    else:
        print('Many')
else:
    print('Input a number please')