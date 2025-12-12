import csv
def read_students(filename, min_age, min_average):
    with open(filename,encoding = 'utf-8') as csvfile:
        filereader = csv.reader(csvfile)
        for row in filereader:
            if row[0]=='name':
                print('Имя |Фамилия |Возраст |Средн.балл\n-------------------------------')
            elif row[2]>= min_age and row[3] >= min_average:
                print(' |'.join(row))


def add_student(filename, name, surname, age, average_score):
    with open(filename,'a',encoding='utf-8',newline='') as csvfile:
        filewriter = csv.writer(csvfile,delimiter=',')
        filewriter.writerow([name,surname,age,average_score])
        
while True:
    choice = input('Выберите команду ("r" для чтения, "w" для записи,"e" для выхода):')
    if choice == 'e':
        break
    elif choice == 'r':
        age=input('Укажите минимальный возраст:')
        score = input('Укажите минимально допустимый средний балл:')
        print(f'Студенты старше {age} года со средним баллом больше {score}:')
        read_students('students.csv',age,score)
        
    elif choice == 'w':
        name_st=input('Введите имя студента: ')
        surn_st=input('Введите фамилию студента: ')
        age_st=input('Введите возраст студента: ')
        score_st=input('Введите средний балл студента: ')
        add_student('students.csv',name_st,surn_st,age_st,score_st)
        print('Новый студент успешно добавлен!')
        
    else:
        print('Неверная команда')
        
