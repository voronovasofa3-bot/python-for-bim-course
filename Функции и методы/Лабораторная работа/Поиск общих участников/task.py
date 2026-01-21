# TODO Напишите функцию find_common_participants
def find_common_participants(participants_first_group, participants_second_group, delimiter=','):
    """
    Находит общих участников в двух группах.

    Аргументы:
        participants_first_group (str): строка с фамилиями первой группы, разделённых delimiter
        participants_second_group (str): строка с фамилиями второй группы, разделённых delimiter
        delimiter (str): разделитель между фамилиями (по умолчанию запятая)

    Возвращает:
        list: отсортированный по алфавиту список общих фамилий
    """
    # Разделяем строки на списки
    group1 = participants_first_group.split(delimiter)
    group2 = participants_second_group.split(delimiter)

    # Находим пересечение с помощью множеств
    common = set(group1) & set(group2)

    # Возвращаем отсортированный список
    return sorted(list(common))


participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

# TODO Проверьте работу функции с разделителем отличным от запятой
common_participants = find_common_participants(
    participants_first_group,
    participants_second_group,
    delimiter='|'
)

print(common_participants)


