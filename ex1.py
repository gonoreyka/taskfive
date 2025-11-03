documents = [
 {'type': 'passport', 'number': '2207 876234', 'name': 'Василий Гупкин'},
 {'type': 'invoice', 'number': '11-2', 'name': 'Геннадий Покемонов'},
 {'type': 'insurance', 'number': '10006', 'name': 'Аристарх Павлов'}
]
directories = {
 '1': ['2207 876234', '11-2'],
 '2': ['10006'],
 '3': []
}
command = input('enter command: ')

if command == 'p':
    while True:
        doc_num = input('enter document number: ')
        if doc_num == 'q':
            break
        # Поиск документа по номеру
        found = False
        for doc in documents:
            if doc['number'] == doc_num:
                print(f"Владелец документа: {doc['name']}")
                found = True
                break

        if not found:
            print("Документ с таким номером не найден.")

if command == 's':
    while True:
        doc_num = input('enter document number: ')
        if doc_num == 'q':
            break
        # Поиск документа по номеру
        found_shelf = None
        for shelf, docs in directories.items():
            if doc_num in docs:
                found_shelf = shelf
                break

        if found_shelf:
            print(f"Документ {doc_num} находится на полке {found_shelf}")
        else:
            print(f"Документ {doc_num} не найден")





