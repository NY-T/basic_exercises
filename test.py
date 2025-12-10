school_students = [
    [  # это – первый класс
        {'first_name': 'Вася'},
        {'first_name': 'Вася'},
    ],
    [  # это – второй класс
        {'first_name': 'Маша'},
        {'first_name': 'Маша'},
        {'first_name': 'Оля'},
    ],[  # это – третий класс
        {'first_name': 'Женя'},
        {'first_name': 'Петя'},
        {'first_name': 'Женя'},
        {'first_name': 'Саша'},
    ],
]
for class_index, class_students in enumerate(school_students, start=1):
    # Словарь для подсчета имен
    name_counts = {}
    
    # Подсчитываем имена в классе
    for student in class_students:
        name = student['first_name']
        if name in name_counts:
            name_counts[name] += 1
        else:
            name_counts[name] = 1
    
    # Находим имя с максимальным количеством повторений
    most_common_name = max(name_counts, key=name_counts.get)
    
    # Выводим результат
    print(f"Самое частое имя в классе {class_index}: {most_common_name}")