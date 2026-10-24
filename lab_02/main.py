def load_data(filename):
    participants = []
    errors = []
    seen_ids = set()

    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line_number, line in enumerate(f, start=1):
                line = line.strip()
                if not line:
                    continue

                parts = line.split(';')

                if len(parts) != 6:
                    errors.append({'line': line_number, 'error': 'неверное количество полей'})
                    continue

                number_str = parts[0].strip()
                name = parts[1].strip()
                group = parts[2].strip()
                
                try:
                    number = int(number_str)
                    if number < 1:
                        raise ValueError
                except ValueError:
                    errors.append({'line': line_number, 'error': 'номер участника должен быть положительным целым числом'})
                    continue
                
                if number in seen_ids:
                    errors.append({'line': line_number, 'error': f'повторяющийся номер участника {number}'})
                    continue
                
                if not name or not group:
                    errors.append({'line': line_number, 'error': 'имя или группа не могут быть пустыми'})
                    continue

                scores = []
                score_valid = True
                for i in range(3, 6):
                    try:
                        # Удаляем все пробелы внутри числа, чтобы int() не выдал ошибку
                        score_str = parts[i].replace(' ', '')
                        score = int(score_str)
                        if score < 0 or score > 100:
                            raise ValueError
                        scores.append(score)
                    except ValueError:
                        errors.append({'line': line_number, 'error': 'балл должен быть целым числом от 0 до 100'})
                        score_valid = False
                        break

                if not score_valid:
                    continue

                seen_ids.add(number)
                participants.append({
                    'id': number,
                    'name': name,
                    'group': group,
                    'scores': scores
                })

    except FileNotFoundError:
        print(f"Ошибка: файл {filename} не найден.")
        return [], []

    return participants, errors


# === ШАГ 1: ФУНКЦИЯ ДЛЯ ВЫЧИСЛЕНИЙ 
def calculate_metrics(participants):
    for p in participants:
        total = sum(p['scores'])
        average = round(total / 3, 2)

        if total >= 240:
            category = "Отличный результат"
        elif total >= 180:
            category = "Хороший результат"
        elif total >= 120:
            category = "Удовлетворительный результат"
        else:
            category = "Требуется подготовка"
        
        # Отбор: итоговый >= 180 И каждый балл >= 50
        passed = (total >= 180) and all(score >= 50 for score in p['scores'])

        p['total_score'] = total
        p['average_score'] = average
        p['category'] = category
        p['passed'] = passed


def show_statistics(participants):
    print("\n" + "=" * 50)
    print("СТАТИСТИКА ПО ТУРНИРУ")
    print("=" * 50)

    # 5.8 Уникальные группы
    unique_groups = sorted(list(set(p['group'] for p in participants)))
    print(f"\nУникальные группы ({len(unique_groups)}): {', '.join(unique_groups)}")

    # 5.6 Статистика по группам
    print("\n--- Статистика по группам ---")
    for group in unique_groups:
        group_members = [p for p in participants if p['group'] == group]
        count = len(group_members)
        avg_total = round(sum(p['total_score'] for p in group_members) / count, 2)
        max_total = max(p['total_score'] for p in group_members)
        leaders = [p['name'] for p in group_members if p['total_score'] == max_total]
        
        leader_str = ", ".join(leaders)
        print(f"Группа {group}: {count} чел., Сред. итог: {avg_total}, Макс. итог: {max_total} ({leader_str})")

    # 5.7 Статистика по задачам
    print("\n--- Статистика по задачам ---")
    # Списки баллов
    task1 = [p['scores'][0] for p in participants]
    task2 = [p['scores'][1] for p in participants]
    task3 = [p['scores'][2] for p in participants]
    
    for i, task_scores in enumerate([task1, task2, task3], start=1):
        print(f"Задача {i}: Сред {sum(task_scores)/len(task_scores):.2f}, Мин {min(task_scores)}, Макс {max(task_scores)}")
    
    print("=" * 50 + "\n")


# === ШАГ 2: ОСНОВНОЕ МЕНЮ 
def main():
    participants, errors = load_data('input.txt')
    calculate_metrics(participants)
    unique_groups = sorted(list(set(p['group'] for p in participants)))

    while True:
        print("\n1. Показать всех участников")
        print("2. Показать общий рейтинг")
        print("3. Найти участников по группе")
        print("4. Найти участников по части имени")
        print("5. Показать участников, прошедших отбор")
        print("6. Показать статистику")
        print("7. Сохранить отчёт")
        print("0. Завершить программу")
        
        choice = input("Выберите пункт: ")

        if choice == '1':
            print(f"{'№':<5} {'Имя':<20} {'Группа':<10} {'Баллы':<25} {'Итог':<5} {'Сред':<6} Категория")
            print("-" * 90)
            for p in participants:
                scores_str = ", ".join(map(str, p['scores']))
                print(f"{p['id']:<5} {p['name']:<20} {p['group']:<10} [{scores_str}] {p['total_score']:<5} {p['average_score']:<6} {p['category']}")

        elif choice == '2':
            rating = sorted(participants, key=lambda x: (-x['total_score'], x['name']))
        
            print(f"\n{'Место':<6} {'Имя':<20} {'Итоговый балл':<15}")
            print("-" * 45)
            for i, p in enumerate(rating, start=1):
                print(f"{i:<6} {p['name']:<20} {p['total_score']:<15}")

        elif choice == '3':
            group_input = input("Введите название группы (например, ПИ-101): ").strip().lower()
            filtered = [p for p in participants if p['group'].lower() == group_input]
        
            if not filtered:
                print(f"В группе {group_input.upper()} участников не найдено.")
            else:
                print(f"\nУчастники группы {group_input.upper()}:")
                for p in filtered:
                    print(f"- {p['name']} (Итог: {p['total_score']})")

        elif choice == '4':
            name_part = input("Введите часть имени: ").strip().lower()
            found = [p for p in participants if name_part in p['name'].lower()]
        
            if not found:
                print("Участников с таким именем не найдено.")
            else:
                print("Найдены:")
                for p in found:
                    print(f"- {p['name']} (Группа: {p['group']}, Итог: {p['total_score']})")

        elif choice == '5':
            selected = [p for p in participants if p['passed']]
        
            if not selected:
                print("Участников, прошедших отбор, нет.")
            else:
                print("Прошедшие отбор (Итог >= 180 и каждый балл >= 50):")
                for p in selected:
                    print(f"- {p['name']} (Группа: {p['group']}, Итог: {p['total_score']})")
        
        elif choice == '6':
            show_statistics(participants)

        elif choice == '7':
            try:
                with open('report.txt', 'w', encoding='utf-8') as f:
                    f.write("ОТЧЕТ ПО РЕЗУЛЬТАТАМ УЧЕБНОГО ТУРНИРА\n")
                    f.write("=" * 40 + "\n\n")
                
                    # 5.9.1, 5.9.2
                    f.write(f"Корректных записей: {len(participants)}\n")
                    f.write(f"Некорректных записей: {len(errors)}\n\n")
                
                    # 5.9.3
                    f.write("Уникальные группы: " + ", ".join(sorted(list(set(p['group'] for p in participants)))) + "\n\n")
                
                    # 5.9.4 Общий рейтинг
                    f.write("ОБЩИЙ РЕЙТИНГ:\n")
                    rating = sorted(participants, key=lambda x: (-x['total_score'], x['name']))
                    f.write(f"{'Имя':<20} {'Итог':<5}\n")
                    for p in rating:
                        f.write(f"{p['name']:<20} {p['total_score']:<5}\n")
                    f.write("\n")

                    # 5.9.5 Прошедшие отбор
                    f.write("УЧАСТНИКИ, ПРОШЕДШИЕ ОТБОР:\n")
                    selected = [p for p in participants if p['passed']]
                    if selected:
                        for p in selected:
                            f.write(f"- {p['name']} ({p['group']})\n")
                    else:
                        f.write("Нет\n")
                    f.write("\n")

                    # 5.9.6 Статистика по группам
                    f.write("СТАТИСТИКА ПО ГРУППАМ:\n")
                    for group in unique_groups:
                        group_members = [p for p in participants if p['group'] == group]
                        count = len(group_members)
                        if count == 0:
                            continue
                
                        avg_total = round(sum(p['total_score'] for p in group_members) / count, 2)
                        max_total = max(p['total_score'] for p in group_members)
                
                        
                        leaders = [p['name'] for p in group_members if p['total_score'] == max_total]
                        leaders_str = ", ".join(leaders)
                
        
                        f.write(f"{group}: {count} чел., Сред: {avg_total}, Макс: {max_total} ({leaders_str})\n")
                    f.write("\n")

                    # 5.9.7 Статистика по задачам
                    f.write("СТАТИСТИКА ПО ЗАДАЧАМ:\n")
                    task1 = [p['scores'][0] for p in participants]
                    task2 = [p['scores'][1] for p in participants]
                    task3 = [p['scores'][2] for p in participants]
                    f.write(f"Задача 1: Сред {sum(task1)/len(task1):.2f}, Мин {min(task1)}, Макс {max(task1)}\n")
                    f.write(f"Задача 2: Сред {sum(task2)/len(task2):.2f}, Мин {min(task2)}, Макс {max(task2)}\n")
                    f.write(f"Задача 3: Сред {sum(task3)/len(task3):.2f}, Мин {min(task3)}, Макс {max(task3)}\n\n")

                    # 5.9.8 Список ошибок
                    if errors:
                        f.write("ОШИБКИ ВХОДНЫХ ДАННЫХ:\n")
                        for e in errors:
                            f.write(f"Строка {e['line']}: {e['error']}\n")
                
                print("Отчет успешно сохранен в файл report.txt")
            except Exception as e:
                print(f"Ошибка при сохранении файла: {e}")

        elif choice == '0':
            print("Работа завершена.")
            break
        
        else:
            print("Неизвестный пункт. Попробуйте снова.")



if __name__ == "__main__":
    main()
 