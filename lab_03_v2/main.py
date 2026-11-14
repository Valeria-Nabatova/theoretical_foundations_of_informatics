from data_structures import Node, LinkedList, Stack, Queue

def run_tests():
    """Автоматическая проверка"""
    print("Запуск автоматических проверок...")

    q = Queue()
    try:
        q.dequeue()
        assert False, "Ожидался IndexError для пустой очереди"
    except IndexError:
        pass

    s = Stack()
    try:
        s.pop()
        assert False, "Ожидался IndexError для пустого стека"
    except IndexError:
        pass

    q = Queue()
    q.enqueue({'number': 1})
    q.enqueue({'number': 2})
    assert q.dequeue()['number'] == 1
    assert q.dequeue()['number'] == 2

    s = Stack()
    s.push('A')
    s.push('B')
    assert s.pop() == 'B'
    assert s.pop() == 'A'

    s = Stack()
    s.push('111')
    result = s.remove('999')
    assert result == False

    s = Stack()
    s.push('111')
    s.push('222')
    s.push('333')
    assert s.remove('222') == True

    s = Stack()
    s.push(1)
    assert str(s) == 'Stack(1)'

    ll = LinkedList()
    ll.append(1)
    ll.append(2)
    ll.reverse()
    assert ll.head.value == 2
    assert ll.tail.value == 1

    print("Все проверки пройдены успешно.")
run_tests()



def load_issues(filename):
    """Загрузка данных из файла, проверка и распределение их по структурам"""
    queue_issues = Queue()
    isbn_map = dict()
    history = LinkedList()
    returns_stack = Stack()
    
    errors = []
    correct_count = 0
    seen_numbers = set()
    seen_isbns = set()

    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                if not line:
                    continue
                
                parts = line.split(';')
                
                
                if len(parts) != 5:
                    errors.append(f"Строка {line_num}: неверное количество полей.")
                    continue

                num_str, reader, isbn, section, title = [p.strip() for p in parts]
                
                
                if not num_str.isdigit() or int(num_str) <= 0:
                    errors.append(f"Строка {line_num}: неверный формат номера выдачи.")
                    continue
                
                number = int(num_str)
                if number in seen_numbers:
                    errors.append(f"Строка {line_num}: повторяющийся номер выдачи {number}.")
                    continue
                if not reader or not isbn or not section or not title:
                    errors.append(f"Строка {line_num}: пустое обязательное поле.")
                    continue
                if isbn in seen_isbns:
                    errors.append(f"Строка {line_num}: повторяющийся ISBN {isbn}.")
                    continue

                
                section = section.lower()
                
                
                record = {'number': number, 'reader': reader, 'isbn': isbn, 'section': section, 'title': title}
                
                queue_issues.enqueue(record)
                isbn_map[isbn] = record
                seen_numbers.add(number)
                seen_isbns.add(isbn)
                correct_count += 1
                
    except FileNotFoundError:
        print(f"Ошибка: файл {filename} не найден.")
        return None

    return queue_issues, isbn_map, history, returns_stack, errors, correct_count

def issue_book(queue, history, returns_stack):
    """Выдает книгу из очереди (FIFO)."""
    try:
        record = queue.dequeue()
        history.append(record)
        returns_stack.push(record['isbn'])
        print(f"\nУспех: Выдана книга '{record['title']}' читателю {record['reader']}")
    except IndexError:
        print("\nОшибка: Очередь выдач пуста.")

def return_book(returns_stack, isbn_map):
    """Возвращает книгу по ISBN, удаляя её из стека возвратов."""
    isbn = input("Введите ISBN возвращаемой книги: ").strip()
    
 
    if isbn not in isbn_map:
        print("Ошибка: Книга с таким ISBN не найдена в базе выдач.")
        return

    
    success = returns_stack.remove(isbn)
    if success:
        print(f"Успех: Книга с ISBN {isbn} успешно возвращена.")
    else:
        print("Ошибка: Книга с таким ISBN не числится в списке активных выдач (стек пуст или она уже возвращена).")

def cancel_last_issue(returns_stack):
    """Хранение ISBN выданных, но еще не возвращенных книг"""
    try:
        isbn = returns_stack.pop()
        print(f"Успех: Последняя выдача отменена. ISBN: {isbn}")
    except IndexError:
        print("Ошибка: Стек возвратов пуст. Отменять нечего.")

def show_history(history):
    """Рекурсивный вывод полной истории выдач связного списка."""
    print("\n--- История выдач ---")
    if not history.head:
        print("История пуста.")
        return
        
    
    def recursive_print(node):
        if not node:
            return
        rec = node.value
        print(f"№{rec['number']}: {rec['title']} (Читатель: {rec['reader']})")
        recursive_print(node.next)
        
    recursive_print(history.head)

def find_book_in_history_recursive(node, target_isbn):
    """Рекурсивно ищет книгу по ISBN в связном списке истории."""
    if not node:
        return None
    
    current_record = node.value
    if current_record['isbn'] == target_isbn:
        return current_record
        
    return find_book_in_history_recursive(node.next, target_isbn)

def reverse_history(history):
    """Разворачивает связный список истории, меняя ссылки next, и возвращает новый порядок."""
    history.reverse()
    print("История выдач успешно развернута.")

def show_statistics(isbn_map):
    """Считает статистику по разделам."""
    if not isbn_map:
        print("Нет данных для статистики.")
        return
        
    stats = {}
    for record in isbn_map.values():
        section = record['section']
        if section not in stats:
            stats[section] = {'total': 0, 'active': 0, 'last_num': 0, 'max_num': 0}
        
        stats[section]['total'] += 1
        stats[section]['active'] += 1  
        stats[section]['max_num'] = max(stats[section]['max_num'], record['number'])
        stats[section]['last_num'] = record['number']

    print("\n--- Статистика по разделам ---")
    for section in sorted(stats.keys()):
        data = stats[section]
        print(f"Раздел '{section}':")
        print(f"  Всего выдач: {data['total']}")
        print(f"  Активно (не возвращено): {data['active']}")
        print(f"  Макс. номер выдачи: {data['max_num']}")

def find_book_by_isbn(isbn_map):
    """Поиск книги по ISBN через хэш-таблицу."""
    isbn = input("Введите ISBN для поиска: ").strip()
    record = isbn_map.get(isbn)
    if record:
        print("\nКнига найдена:")
        print(f"Номер: {record['number']}, Название: {record['title']}")
        print(f"Читатель: {record['reader']}, Раздел: {record['section']}")
    else:
        print("Книга с таким ISBN не найдена в базе выдач.")

def save_report(filename, correct_count, errors, isbn_map, history):
    """Формирует и сохраняет файл issues_report.txt."""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"Количество корректных записей: {correct_count}\n")
            f.write(f"Количество некорректных записей: {len(errors)}\n\n")
            
            sections = sorted(list({rec['section'] for rec in isbn_map.values()}))
            f.write("Уникальные разделы: " + ", ".join(sections) + "\n\n")
            
            f.write("Статистика по разделам (активных):\n")

            stats = {}
            for record in isbn_map.values():
                section = record['section']
                if section not in stats:
                    stats[section] = {'total' : 0, 'active': 0, 'max_num': 0}
                    stats[section]['total'] += 1
                    stats[section]['active'] += 1
                    stats[section]['max_num'] = max(stats[section]['max_num'], record['number'])

            for section in sorted(stats.keys()):
                data = stats[section]
                f.write(f"Раздел '{section}':\n")
                f.write(f" Количество выдач: {data['total']}\n")
                f.write(f" Активно (не возвращено): {data['active']}\n")
                f.write(f" Макс. номер выдачи: {data['max_num']}\n")
            f.write("\n")


            f.write("\nСписок выданных книг (из истории выдач):\n")
            current = history.head
            while current:
                rec = current.value
                f.write(f"№{rec['number']}: {rec['title']}\n")
                current = current.next
                
            
            if errors:
                f.write("\nОшибки входных данных:\n")
                for err in errors:
                    f.write(err + "\n")
                    
        print(f"Отчет успешно сохранен в {filename}")
    except Exception as e:
        print(f"Ошибка при сохранении отчета: {e}")

def main():
    
    result = load_issues('issues.txt')
    if not result:
        return
        
    queue_issues, isbn_map, history, returns_stack, errors, correct_count = result

    print("=== Программа 'Каталог библиотеки' запущена ===")
    print(f"Загружено {correct_count} корректных записей.")
    if errors:
        print(f"Найдено {len(errors)} ошибок в файле. Смотрите issues_report.txt после сохранения.")

    
    while True:
        print("\n" + "="*20)
        print("1. Показать очередь выдач")
        print("2. Выдать книгу")
        print("3. Вернуть книгу по ISBN")
        print("4. Отменить последнюю выдачу")
        print("5. Показать историю выдач")
        print("6. Развернуть историю")
        print("7. Показать статистику")
        print("8. Найти книгу по ISBN")
        print("9. Сохранить отчёт")
        print("0. Завершить программу")
        
        choice = input("Выберите действие: ")

        if choice == '1':
            print("\nТекущая очередь выдач (FIFO):")
            print(queue_issues)
        elif choice == '2':
            issue_book(queue_issues, history, returns_stack)
        elif choice == '3':
            return_book(returns_stack, isbn_map)
        elif choice == '4':
            cancel_last_issue(returns_stack)
        elif choice == '5':
            show_history(history)
        elif choice == '6':
            reverse_history(history)
        elif choice == '7':
            show_statistics(isbn_map)
        elif choice == '8':
            isbn = input("Введите ISBN для поиска: ").strip()
            record = isbn_map.get(isbn)
            if record:
                print(f"\n[Поиск в активных выдачах] Книга найдена:")
                print(f"Номер: {record['number']}, Название: {record['title']}")
            else:
                print(f"\n[Поиск в активных выдачах] Книга не числится как активная.")
            found_in_history = find_book_in_history_recursive(history.head, isbn)
            if found_in_history:
                print(f"[Поиск в истории выдач] Книга найдена в истории выдач: {found_in_history['title']}")
            else:
                print(f"[Поиск в истории выдач] Книги с таким ISBN нет в истории выдач.")
        elif choice == '9':
            save_report('issues_report.txt', correct_count, errors, isbn_map, history)
        elif choice == '0':
            print("Завершение работы.")
            break
        else:
            print("Неизвестный пункт. Попробуйте снова.")

if __name__ == "__main__":
    main()