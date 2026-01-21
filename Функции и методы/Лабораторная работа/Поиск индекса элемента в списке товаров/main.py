
# TODO Напишите функцию для поиска индекса товара
def find_first_occurrence(items_list, item_to_find):
    """
    Возвращает индекс первого вхождения товара в списке.
    Если товар не найден — возвращает None.
    """
    for index, item in enumerate(items_list):
        if item == item_to_find:
            return index
    return None


items_list = ['яблоко', 'банан', 'апельсин', 'груша', 'киви', 'banан']

for find_item in ['банан', 'груша', 'персик']:
    index_item = find_first_occurrence(items_list, find_item)  # Вызов вашей функции
    if index_item is not None:
        print(f"Первое вхождение товара '{find_item}' имеет индекс {index_item}.")
    else:
        print(f"Товар '{find_item}' не найден в списке.")



