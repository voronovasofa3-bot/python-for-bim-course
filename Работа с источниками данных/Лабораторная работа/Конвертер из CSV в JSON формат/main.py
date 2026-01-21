# TODO импортировать необходимые модули
import csv
import json

INPUT_FILENAME = "input.csv"
OUTPUT_FILENAME = "output.json"


def task() -> None:
    # TODO считать содержимое csv файла
    data = []

    with open(INPUT_FILENAME, 'r', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile, delimiter=',', lineterminator='\n')
        headers = next(reader)  # Получаем заголовки (названия столбцов)

        for row in reader:
            # Создаём словарь: ключ — название столбца, значение — значение в строке
            record = {headers[i]: row[i] for i in range(len(headers))}
            data.append(record)

    # TODO Сериализовать в файл с отступами равными 4
    with open(OUTPUT_FILENAME, 'w', encoding='utf-8') as jsonfile:
        json.dump(data, jsonfile, ensure_ascii=False, indent=4)


if __name__ == '__main__':
    # Нужно для проверки
    task()

    with open(OUTPUT_FILENAME) as output_f:
        for line in output_f:
            print(line, end="")





