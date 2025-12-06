import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Используем non-interactive backend для серверной среды
import matplotlib.pyplot as plt
import seaborn as sns
from collections import defaultdict
import warnings
warnings.filterwarnings('ignore')

# Настройка стиля для красивых графиков
plt.style.use('default')
sns.set_palette("husl")

def load_names_data():
    """Загрузка данных об именах из CSV файлов"""
    try:
        print("Загрузка данных о мужских именах...")
        men_data = pd.read_csv('Number_of_names_man.csv', sep=';', encoding='utf-8')
        
        print("Загрузка данных о женских именах...")
        women_data = pd.read_csv('Number_of_names_woman.csv', sep=';', encoding='utf-8')
        
        # Удаляем строки с описанием столбцов (вторая строка)
        men_data = men_data[men_data['ID'] != 'Код'].copy()
        women_data = women_data[women_data['ID'] != 'Код'].copy()
        
        # Преобразуем числовые столбцы
        men_data['NumberOfPersons'] = pd.to_numeric(men_data['NumberOfPersons'])
        women_data['NumberOfPersons'] = pd.to_numeric(women_data['NumberOfPersons'])
        men_data['Year'] = pd.to_numeric(men_data['Year'])
        women_data['Year'] = pd.to_numeric(women_data['Year'])
        
        # Добавляем пол
        men_data['Gender'] = 'Мужской'
        women_data['Gender'] = 'Женский'
        
        # Объединяем данные
        all_data = pd.concat([men_data, women_data], ignore_index=True)
        
        print(f"Данные загружены успешно:")
        print(f"- Мужские имена: {len(men_data)} записей")
        print(f"- Женские имена: {len(women_data)} записей")
        print(f"- Всего записей: {len(all_data)}")
        
        return all_data, men_data, women_data
    except Exception as e:
        print(f"Ошибка при загрузке данных: {e}")
        return None, None, None

def task1_top_100_names(data):
    """Задача 1: Топ 100 популярных имен за период с 2015 по 2025 год"""
    print("\n=== ЗАДАНИЕ 1: Топ 100 популярных имен ===")
    
    # Группируем по именам и суммируем количество
    name_totals = data.groupby('Name')['NumberOfPersons'].sum().sort_values(ascending=False)
    top_100 = name_totals.head(100)
    
    try:
        # Создаем график
        plt.figure(figsize=(20, 15))
        
        # Разбиваем на части для лучшей читаемости
        top_50 = top_100.head(50)
        bottom_50 = top_100.tail(50)
        
        # Первый график - топ 50
        plt.subplot(2, 1, 1)
        bars1 = plt.barh(range(len(top_50)), top_50.values, color='steelblue')
        plt.yticks(range(len(top_50)), top_50.index, fontsize=8)
        plt.xlabel('Количество человек', fontsize=12)
        plt.title('Топ-50 популярных имен за период 2015-2025', fontsize=14, fontweight='bold')
        plt.gca().invert_yaxis()
        
        # Добавляем значения на столбцы
        for i, (bar, value) in enumerate(zip(bars1, top_50.values)):
            plt.text(value + max(top_50.values) * 0.01, i, f'{value}', 
                    va='center', fontsize=8)
        
        # Второй график - места 51-100
        plt.subplot(2, 1, 2)
        bars2 = plt.barh(range(len(bottom_50)), bottom_50.values, color='lightcoral')
        plt.yticks(range(len(bottom_50)), bottom_50.index, fontsize=8)
        plt.xlabel('Количество человек', fontsize=12)
        plt.title('Места 51-100 популярных имен за период 2015-2025', fontsize=14, fontweight='bold')
        plt.gca().invert_yaxis()
        
        # Добавляем значения на столбцы
        for i, (bar, value) in enumerate(zip(bars2, bottom_50.values)):
            plt.text(value + max(bottom_50.values) * 0.01, i, f'{value}', 
                    va='center', fontsize=8)
        
        plt.tight_layout()
        plt.savefig('task1_top_100_names.png', dpi=150, bbox_inches='tight')
        plt.close()
        print("✓ График сохранен: task1_top_100_names.png")
        
        # Выводим топ-10 для справки
        print("\nТоп-10 самых популярных имен:")
        for i, (name, count) in enumerate(top_100.head(10).items(), 1):
            print(f"{i:2d}. {name:<15} - {count:,} человек")
            
    except Exception as e:
        print(f"Ошибка при создании графика: {e}")
    
    return top_100

def task2_top_10_men_by_month(men_data):
    """Задача 2: Топ 10 популярных мужских имен за каждый месяц"""
    print("\n=== ЗАДАНИЕ 2: Топ-10 мужских имен по месяцам ===")
    
    months_order = ['январь', 'февраль', 'март', 'апрель', 'май', 'июнь',
                   'июль', 'август', 'сентябрь', 'октябрь', 'ноябрь', 'декабрь']
    
    try:
        # Создаем сетку графиков 3x4
        fig, axes = plt.subplots(4, 3, figsize=(24, 20))
        axes = axes.flatten()
        
        month_stats = {}
        
        for i, month in enumerate(months_order):
            month_data = men_data[men_data['Month'] == month]
            if len(month_data) > 0:
                top_10 = month_data.nlargest(10, 'NumberOfPersons')
                month_stats[month] = top_10
                
                # Создаем график для месяца
                bars = axes[i].barh(range(len(top_10)), top_10['NumberOfPersons'], 
                                   color=plt.cm.viridis(i/11))
                axes[i].set_yticks(range(len(top_10)))
                axes[i].set_yticklabels(top_10['Name'], fontsize=10)
                axes[i].set_title(f'{month.capitalize()}', fontsize=12, fontweight='bold')
                axes[i].invert_yaxis()
                axes[i].grid(axis='x', alpha=0.3)
                
                # Добавляем значения
                for j, (bar, value) in enumerate(zip(bars, top_10['NumberOfPersons'])):
                    axes[i].text(value + max(top_10['NumberOfPersons']) * 0.02, j, 
                               f'{value}', va='center', fontsize=8)
        
        plt.suptitle('Топ-10 популярных мужских имен по месяцам (2015-2025)', 
                    fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.savefig('task2_men_by_month.png', dpi=150, bbox_inches='tight')
        plt.close()
        print("✓ График сохранен: task2_men_by_month.png")
        
        # Выводим статистику по месяцам
        print("\nТоп-3 мужских имени в каждом месяце:")
        for month in months_order:
            if month in month_stats:
                top_3 = month_stats[month].head(3)
                print(f"\n{month.capitalize()}:")
                for j, (_, row) in enumerate(top_3.iterrows(), 1):
                    print(f"  {j}. {row['Name']} - {row['NumberOfPersons']} человек")
                    
    except Exception as e:
        print(f"Ошибка при создании графика: {e}")

def task3_top_10_women_by_month(women_data):
    """Задача 3: Топ 10 популярных женских имен за каждый месяц"""
    print("\n=== ЗАДАНИЕ 3: Топ-10 женских имен по месяцам ===")
    
    months_order = ['январь', 'февраль', 'март', 'апрель', 'май', 'июнь',
                   'июль', 'август', 'сентябрь', 'октябрь', 'ноябрь', 'декабрь']
    
    try:
        # Создаем сетку графиков 3x4
        fig, axes = plt.subplots(4, 3, figsize=(24, 20))
        axes = axes.flatten()
        
        month_stats = {}
        
        for i, month in enumerate(months_order):
            month_data = women_data[women_data['Month'] == month]
            if len(month_data) > 0:
                top_10 = month_data.nlargest(10, 'NumberOfPersons')
                month_stats[month] = top_10
                
                # Создаем график для месяца
                bars = axes[i].barh(range(len(top_10)), top_10['NumberOfPersons'], 
                                   color=plt.cm.plasma(i/11))
                axes[i].set_yticks(range(len(top_10)))
                axes[i].set_yticklabels(top_10['Name'], fontsize=10)
                axes[i].set_title(f'{month.capitalize()}', fontsize=12, fontweight='bold')
                axes[i].invert_yaxis()
                axes[i].grid(axis='x', alpha=0.3)
                
                # Добавляем значения
                for j, (bar, value) in enumerate(zip(bars, top_10['NumberOfPersons'])):
                    axes[i].text(value + max(top_10['NumberOfPersons']) * 0.02, j, 
                               f'{value}', va='center', fontsize=8)
        
        plt.suptitle('Топ-10 популярных женских имен по месяцам (2015-2025)', 
                    fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.savefig('task3_women_by_month.png', dpi=150, bbox_inches='tight')
        plt.close()
        print("✓ График сохранен: task3_women_by_month.png")
        
        # Выводим статистику по месяцам
        print("\nТоп-3 женских имени в каждом месяце:")
        for month in months_order:
            if month in month_stats:
                top_3 = month_stats[month].head(3)
                print(f"\n{month.capitalize()}:")
                for j, (_, row) in enumerate(top_3.iterrows(), 1):
                    print(f"  {j}. {row['Name']} - {row['NumberOfPersons']} человек")
                    
    except Exception as e:
        print(f"Ошибка при создании графика: {e}")

def task4_top_10_men_overall(men_data):
    """Задача 4: Топ 10 популярных мужских имен за весь период"""
    print("\n=== ЗАДАНИЕ 4: Топ-10 мужских имен за весь период ===")
    
    name_totals = men_data.groupby('Name')['NumberOfPersons'].sum().sort_values(ascending=False)
    top_10 = name_totals.head(10)
    
    try:
        plt.figure(figsize=(14, 10))
        bars = plt.barh(range(len(top_10)), top_10.values, color='steelblue')
        plt.yticks(range(len(top_10)), top_10.index, fontsize=12)
        plt.xlabel('Количество человек', fontsize=14)
        plt.title('Топ-10 популярных мужских имен за период 2015-2025', 
                 fontsize=16, fontweight='bold')
        plt.gca().invert_yaxis()
        
        # Добавляем значения на столбцы
        for i, (bar, value) in enumerate(zip(bars, top_10.values)):
            plt.text(value + max(top_10.values) * 0.02, i, f'{value:,}', 
                    va='center', fontsize=11, fontweight='bold')
        
        plt.grid(axis='x', alpha=0.3)
        plt.tight_layout()
        plt.savefig('task4_men_overall.png', dpi=150, bbox_inches='tight')
        plt.close()
        print("✓ График сохранен: task4_men_overall.png")
        
        print("\nТоп-10 мужских имен за весь период:")
        for i, (name, count) in enumerate(top_10.items(), 1):
            print(f"{i:2d}. {name:<15} - {count:,} человек")
            
    except Exception as e:
        print(f"Ошибка при создании графика: {e}")
    
    return top_10

def task5_top_10_women_overall(women_data):
    """Задача 5: Топ 10 популярных женских имен за весь период"""
    print("\n=== ЗАДАНИЕ 5: Топ-10 женских имен за весь период ===")
    
    name_totals = women_data.groupby('Name')['NumberOfPersons'].sum().sort_values(ascending=False)
    top_10 = name_totals.head(10)
    
    try:
        plt.figure(figsize=(14, 10))
        bars = plt.barh(range(len(top_10)), top_10.values, color='hotpink')
        plt.yticks(range(len(top_10)), top_10.index, fontsize=12)
        plt.xlabel('Количество человек', fontsize=14)
        plt.title('Топ-10 популярных женских имен за период 2015-2025', 
                 fontsize=16, fontweight='bold')
        plt.gca().invert_yaxis()
        
        # Добавляем значения на столбцы
        for i, (bar, value) in enumerate(zip(bars, top_10.values)):
            plt.text(value + max(top_10.values) * 0.02, i, f'{value:,}', 
                    va='center', fontsize=11, fontweight='bold')
        
        plt.grid(axis='x', alpha=0.3)
        plt.tight_layout()
        plt.savefig('task5_women_overall.png', dpi=150, bbox_inches='tight')
        plt.close()
        print("✓ График сохранен: task5_women_overall.png")
        
        print("\nТоп-10 женских имен за весь период:")
        for i, (name, count) in enumerate(top_10.items(), 1):
            print(f"{i:2d}. {name:<15} - {count:,} человек")
            
    except Exception as e:
        print(f"Ошибка при создании графика: {e}")
    
    return top_10

def additional_analysis(all_data, men_data, women_data):
    """Дополнительный анализ - сравнение полов и динамика по годам"""
    print("\n=== ДОПОЛНИТЕЛЬНЫЙ АНАЛИЗ ===")
    
    try:
        # Сравнение общего количества имен по полу
        total_men = men_data['NumberOfPersons'].sum()
        total_women = women_data['NumberOfPersons'].sum()
        
        plt.figure(figsize=(12, 6))
        
        plt.subplot(1, 2, 1)
        plt.pie([total_men, total_women], labels=['Мужские', 'Женские'], 
               autopct='%1.1f%%', colors=['lightblue', 'pink'])
        plt.title('Распределение имен по полу')
        
        # Динамика по годам
        plt.subplot(1, 2, 2)
        men_yearly = men_data.groupby('Year')['NumberOfPersons'].sum()
        women_yearly = women_data.groupby('Year')['NumberOfPersons'].sum()
        
        plt.plot(men_yearly.index, men_yearly.values, marker='o', label='Мужские', color='blue')
        plt.plot(women_yearly.index, women_yearly.values, marker='s', label='Женские', color='red')
        plt.xlabel('Год')
        plt.ylabel('Количество человек')
        plt.title('Динамика количества имен по годам')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('additional_analysis.png', dpi=150, bbox_inches='tight')
        plt.close()
        print("✓ График сохранен: additional_analysis.png")
        
        print(f"\nОбщая статистика:")
        print(f"Мужские имена: {total_men:,} человек")
        print(f"Женские имена: {total_women:,} человек")
        print(f"Всего: {total_men + total_women:,} человек")
        print(f"Разница: {abs(total_men - total_women):,} человек")
        
    except Exception as e:
        print(f"Ошибка при дополнительном анализе: {e}")

def main():
    """Основная функция - выполняет все задания"""
    print("="*60)
    print("АНАЛИЗ ПОПУЛЯРНОСТИ ИМЕН В МОСКВЕ (2015-2025)")
    print("="*60)
    
    # Загружаем данные
    all_data, men_data, women_data = load_names_data()
    
    if all_data is None:
        print("Не удалось загрузить данные. Проверьте файлы CSV.")
        return
    
    # Выполняем все задания
    top_100 = task1_top_100_names(all_data)
    task2_top_10_men_by_month(men_data)
    task3_top_10_women_by_month(women_data)
    top_10_men = task4_top_10_men_overall(men_data)
    top_10_women = task5_top_10_women_overall(women_data)
    
    # Дополнительный анализ
    additional_analysis(all_data, men_data, women_data)
    
    print("\n" + "="*60)
    print("АНАЛИЗ ЗАВЕРШЕН УСПЕШНО!")
    print("="*60)
    print("\nСозданные файлы:")
    print("1. task1_top_100_names.png - Топ-100 популярных имен")
    print("2. task2_men_by_month.png - Топ-10 мужских имен по месяцам")
    print("3. task3_women_by_month.png - Топ-10 женских имен по месяцам")
    print("4. task4_men_overall.png - Топ-10 мужских имен за весь период")
    print("5. task5_women_overall.png - Топ-10 женских имен за весь период")
    print("6. additional_analysis.png - Дополнительный анализ")
    print("\nВсе задания выполнены согласно техническому заданию.")

if __name__ == "__main__":
    main()