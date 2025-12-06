import matplotlib.pyplot as plt
import numpy as np
from collections import Counter

# ЗАДАЧИ ПО СОРТИРОВКЕ
def task1_sort_descending(numbers):
    # Sort numbers in descending order without built-in sort
    def bubble_sort(arr):
        n = len(arr)
        for i in range(n):
            swapped = False
            for j in range(0, n-i-1):
                if arr[j] < arr[j+1]:
                    arr[j], arr[j+1] = arr[j+1], arr[j]
                    swapped = True
            if not swapped:
                break
        return arr
    return bubble_sort(numbers.copy())
    
def task2_sort_by_length(strings):
    # Sort strings by length (ascending)
    return sorted(strings, key=len)

def task3_sort_by_digit_sum(numbers):
    # Sort numbers by sum of their digits
    def digit_sum(n):
        return sum(int(d) for d in str(abs(n)))
    return sorted(numbers, key=digit_sum)

def task4_sort_by_frequency(words):
    # Sort words by frequency (descending) and alphabetically
    freq = Counter(words)
    return sorted(words, key=lambda x: (-freq[x], x))
def task5_sort_with_indices(numbers):
    # Sort numbers while preserving original indices
    indexed = [(i, num) for i, num in enumerate(numbers)]
    return sorted(indexed, key=lambda x: x[1])
def task6_sort_remove_duplicates(numbers):
    # Sort numbers after removing duplicates
    return sorted(set(numbers))

# ЗАДАЧИ 
def task1_histogram():
    grades = [4, 5, 3, 4, 5, 5, 4, 3, 2, 4]
    plt.figure(figsize=(8, 6))
    plt.hist(grades, bins=5, alpha=0.7, color='skyblue', edgecolor='black')
    plt.xlabel('Оценки')
    plt.ylabel('Количество студентов')
    plt.title('Распределение оценок студентов')
    plt.grid(True, alpha=0.3)
    plt.show()

def task2_linear_graph():
    x = np.linspace(-10, 10, 100)
    y = x**2
    plt.figure(figsize=(8, 6))
    plt.plot(x, y, color='blue', linewidth=2)
    plt.xlabel('x')
    plt.ylabel('y = x²')
    plt.title('График функции y = x²')
    plt.grid(True, alpha=0.3)
    plt.show()

def task3_pie_chart():
    categories = ['Электроника', 'Одежда', 'Книги', 'Спорт', 'Дом и сад']
    sales = [35, 25, 15, 15, 10]
    plt.figure(figsize=(8, 8))
    plt.pie(sales, labels=categories, autopct='%1.1f%%', startangle=90)
    plt.title('Распределение продаж по категориям товаров')
    plt.axis('equal')
    plt.show()

def task4_multiple_graphs():
    x = np.linspace(0, 2*np.pi, 100)
    y_sin = np.sin(x)
    y_cos = np.cos(x)
    plt.figure(figsize=(10, 6))
    plt.plot(x, y_sin, color='red', linestyle='-', linewidth=2, label='sin(x)')
    plt.plot(x, y_cos, color='blue', linestyle='--', linewidth=2, label='cos(x)')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Графики функций sin(x) и cos(x)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()

def task5_combined_graph():
    months = ['Янв', 'Фев', 'Мар', 'Апр', 'Май', 'Июн']
    sales = [120, 150, 180, 130, 200, 170]
    plt.figure(figsize=(10, 6))
    plt.bar(months, sales, alpha=0.6, color='lightblue', label='Продажи')
    plt.plot(months, sales, color='red', marker='o', linewidth=2, markersize=6, label='Тренд')
    plt.scatter(months, sales, color='darkblue', s=50, alpha=0.8, zorder=5)
    plt.xlabel('Месяцы')
    plt.ylabel('Продажи (тыс. руб.)')
    plt.title('Комбинированный график продаж')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()

def task6_3d_graph():
    from mpl_toolkits.mplot3d import Axes3D
    x = np.linspace(-5, 5, 50)
    y = np.linspace(-5, 5, 50)
    X, Y = np.meshgrid(x, y)
    Z = np.sin(np.sqrt(X**2 + Y**2))
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    surf = ax.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8)
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z = sin(√(x² + y²))')
    ax.set_title('3D поверхность функции z = sin(√(x² + y²))')
    fig.colorbar(surf, shrink=0.5, aspect=5)
    plt.show()

# ТЕСТИРОВАНИЕ ВСЕХ ЗАДАЧ
def test_all_tasks():
    print("="*60)
    print("ТЕСТИРОВАНИЕ ЗАДАЧ ПО СОРТИРОВКЕ")
    print("="*60)
    numbers1 = [5, 2, 9, 1, 5]
    print("\n1. Сортировка чисел по убыванию:")
    print(f"Исходный список: {numbers1}")
    print(f"Результат: {task1_sort_descending(numbers1)}")
    strings = ["apple", "banana", "kiwi", "pear"]
    print("\n2. Сортировка строк по длине:")
    print(f"Исходный список: {strings}")
    print(f"Результат: {task2_sort_by_length(strings)}")
    numbers3 = [123, 45, 6, 789]
    print("\n3. Сортировка по сумме цифр:")
    print(f"Исходный список: {numbers3}")
    print(f"Результат: {task3_sort_by_digit_sum(numbers3)}")
    words = ["apple", "banana", "apple", "cherry", "banana"]
    print("\n4. Сортировка по частоте встречаемости:")
    print(f"Исходный список: {words}")
    print(f"Результат: {task4_sort_by_frequency(words)}")
    numbers5 = [5, 2, 9, 1]
    print("\n5. Сортировка с сохранением индексов:")
    print(f"Исходный список: {numbers5}")
    print(f"Результат: {task5_sort_with_indices(numbers5)}")
    numbers6 = [5, 2, 9, 1, 5, 2]
    print("\n6. Сортировка с удалением дубликатов:")
    print(f"Исходный список: {numbers6}")
    print(f"Результат: {task6_sort_remove_duplicates(numbers6)}")
    print("\n" + "="*60)
    print("ЗАДАЧИ ПО MATPLOTLIB СОЗДАНЫ")
    print("="*60)
    print("Для отображения графиков вызовите соответствующие функции:")
    print("- task1_histogram()")
    print("- task2_linear_graph()")
    print("- task3_pie_chart()")
    print("- task4_multiple_graphs()")
    print("- task5_combined_graph()")
    print("- task6_3d_graph()")

if __name__ == "__main__":
    test_all_tasks()
    task1_histogram()
    task2_linear_graph()
    task3_pie_chart()
    task4_multiple_graphs()
    task5_combined_graph()
    task6_3d_graph()