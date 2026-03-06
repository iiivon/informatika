numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90, -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]
none_index = numbers.index(None) # находит индекс пропущенного элемента
total_sum = sum(num for num in numbers if num is not None) #суммирует все числа, исключая None
count = len(numbers)# вычисляет количество элементов
average = total_sum / count # вычисляет среднее арифметическое
numbers[none_index] = average # заменяет None на среднее арифметическое
print("Измененный список:", numbers)#выводит измененный список