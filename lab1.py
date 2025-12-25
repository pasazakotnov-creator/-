def sum_odd_elements(arr):
    """Повертає суму непарних елементів масиву"""
    return sum(x for x in arr if int(x) % 2 != 0)


def product_between_min_max(arr):
    """Повертає добуток елементів між мінімальним і максимальним"""
    if not arr:
        return 0
    min_index = arr.index(min(arr))
    max_index = arr.index(max(arr))
    start = min(min_index, max_index) + 1
    end = max(min_index, max_index)
    product = 1
    for i in range(start, end):
        product *= arr[i]
    return product if start < end else 0


def sort_descending(arr):
    """Сортує масив за спаданням без вбудованих функцій"""
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] < arr[j]:
                arr[i], arr[j] = arr[j], arr[i]
    return arr


def main():
    # Введення масиву користувачем
    arr = [float(x) for x in input("Введіть елементи масиву через пробіл: ").split()]

    print("Початковий масив:", arr)
    print("Сума непарних елементів:", sum_odd_elements(arr))
    print("Добуток між мінімальним і максимальним:", product_between_min_max(arr))
    print("Масив, впорядкований за спаданням:", sort_descending(arr.copy()))


if __name__ == "__main__":
    main()