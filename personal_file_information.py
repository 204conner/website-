def main():
    file_name = input('What is the name of the file you wish to work with? ')
    read_or_write = input('Are you going to (R)ead the file or (W)rite the file? ')
    try:
        file = open(file_name, read_or_write)
    except FileNotFoundError:
            print('file cannot be found or created try making a file before reading or makesure names match')
            file_name = input('What is the name of the file you wish to work with? ')
            read_or_write = input('Are you going to (R)ead the file or (W)rite the file? ')
    questions = ('first name', 'last name', 'street address', 'city','state', 'zip code')
    if read_or_write == 'w':
        for i in range(len(questions)):
            x = input(f'Enter the {questions[i]}: ')
            file.write(f'{x}')
        file.close()
    if read_or_write == 'r':
        file = open(file_name, 'r')
        f_name = file.readline()
        while f_name != "":
            f_name = f_name.rstrip('\n')
            l_name = file.readline()
            l_name = l_name.rstrip('\n')
            address = file.readline()
            address = address.rstrip('\n')
            city = file.readline()
            city = city.rstrip('\n')
            state = file.readline()
            state = state.rstrip('\n')
            zip_code = file.readline()
            zip_code = zip_code.rstrip('\n')
            print(f_name, l_name)
            print(address)
            print(city, state, zip_code)
            f_name = file.readline()
if __name__ == '__main__':
    main()