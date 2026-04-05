product_list = ['яблоко', 'банан', 'апельсин', 'груша', 'киви', 'банан'] # Исходный список продуктов
def find_first_index(collection, target):  # функция для поиска индекса товара
    if target in collection:  # проверка нахождения элемента в списке
        return collection.index(target)  # возвращение индекса элемента, если элемент найден
    return None  # возвращение None, если элемента нет в списке

for search_product in ['банан', 'груша', 'персик']: # Поиск индексов для каждого товара из списка запросов
    first_index = find_first_index(product_list, search_product)  # вызов функции для получения индекса товара

    if first_index is not None:  # если функция вернула индекс
        print(f"Первое вхождение товара '{search_product}' имеет индекс {first_index}.")
    else:  # если функция вернула None (товар не найден)
        print(f"Товар '{search_product}' не найден в списке.")