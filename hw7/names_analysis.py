import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import defaultdict
import sys
import os

def load_names_data():
    """Загрузка данных об именах из CSV файлов"""
    try:
        # Читаем данные о мужских именах
        men_data = pd.read_csv('Number_of_names_man.csv', sep=';', encoding='utf-8')
        # Читаем данные о женских именах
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
        
        return all_data, men_data, women_data
    except Exception as e:
        print(f"Ошибка при загрузке данных: {e}")
        return None, None, None

def top_100_names_overall(data):
    """Топ 100 популярных имен за весь период"""
    # Группируем по именам и суммируем количество
    name_totals = data.groupby('Name')['NumberOfPersons'].sum().sort_values(ascending=False)
    top_100 = name_totals.head(100)
    
    # Создаем график
    plt.figure(figsize=(15, 10))
    plt.barh(range(len(top_100)), top_100.values)
    plt.yticks(range(len(top_100)), top_100.index)
    plt.xlabel('Количество человек')
    plt.title('Топ 100 популярных имен за период 2015-2025')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig('top_100_names.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return top_100

def top_10_men_by_month(men_data):
    """Топ 10 популярных мужских имен за каждый месяц"""
    months = men_data['Month'].unique()
    
    fig, axes = plt.subplots(4, 3, figsize=(20, 16))
    axes = axes.flatten()
    
    for i, month in enumerate(sorted(months)):
        if i < 12:  # У нас 12 месяцев
            month_data = men_data[men_data['Month'] == month]
            top_10 = month_data.nlargest(10, 'NumberOfPersons')
            
            axes[i].barh(range(len(top_10)), top_10['NumberOfPersons'])
            axes[i].set_yticks(range(len(top_10)))
            axes[i].set_yticklabels(top_10['Name'])
            axes[i].set_title(f'Топ-10 мужских имен в {month}')
            axes[i].invert_yaxis()
    
    plt.tight_layout()
    plt.savefig('top_10_men_by_month.png', dpi=300, bbox_inches='tight')
    plt.show()

def top_10_women_by_month(women_data):
    """Топ 10 популярных женских имен за каждый месяц"""
    months = women_data['Month'].unique()
    
    fig, axes = plt.subplots(4, 3, figsize=(20, 16))
    axes = axes.flatten()
    
    for i, month in enumerate(sorted(months)):
        if i < 12:  # У нас 12 месяцев
            month_data = women_data[women_data['Month'] == month]
            top_10 = month_data.nlargest(10, 'NumberOfPersons')
            
            axes[i].barh(range(len(top_10)), top_10['NumberOfPersons'])
            axes[i].set_yticks(range(len(top_10)))
            axes[i].set_yticklabels(top_10['Name'])
            axes[i].set_title(f'Топ-10 женских имен в {month}')
            axes[i].invert_yaxis()
    
    plt.tight_layout()
    plt.savefig('top_10_women_by_month.png', dpi=300, bbox_inches='tight')
    plt.show()

def top_10_men_overall(men_data):
    """Топ 10 популярных мужских имен за весь период"""
    name_totals = men_data.groupby('Name')['NumberOfPersons'].sum().sort_values(ascending=False)
    top_10 = name_totals.head(10)
    
    plt.figure(figsize=(12, 8))
    bars = plt.bar(range(len(top_10)), top_10.values, color='skyblue')
    plt.xticks(range(len(top_10)), top_10.index, rotation=45, ha='right')
    plt.xlabel('Имена')
    plt.ylabel('Количество человек')
    plt.title('Топ-10 популярных мужских имен за период 2015-2025')
    
    # Добавляем значения на столбцы
    for bar, value in zip(bars, top_10.values):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50, 
                str(value), ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('top_10_men_overall.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return top_10

def top_10_women_overall(women_data):
    """Топ 10 популярных женских имен за весь период"""
    name_totals = women_data.groupby('Name')['NumberOfPersons'].sum().sort_values(ascending=False)
    top_10 = name_totals.head(10)
    
    plt.figure(figsize=(12, 8))
    bars = plt.bar(range(len(top_10)), top_10.values, color='pink')
    plt.xticks(range(len(top_10)), top_10.index, rotation=45, ha='right')
    plt.xlabel('Имена')
    plt.ylabel('Количество человек')
    plt.title('Топ-10 популярных женских имен за период 2015-2025')
    
    # Добавляем значения на столбцы
    for bar, value in zip(bars, top_10.values):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50, 
                str(value), ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('top_10_women_overall.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return top_10

def analyze_name_trends(data):
    """Анализ трендов популярности имен по годам"""
    # Выбираем топ-10 имен каждого пола
    men_names = data[data['Gender'] == 'Мужской'].groupby('Name')['NumberOfPersons'].sum().nlargest(10).index
    women_names = data[data['Gender'] == 'Женский'].groupby('Name')['NumberOfPersons'].sum().nlargest(10).index
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(15, 12))
    
    # График для мужских имен
    for name in men_names:
        name_data = data[(data['Name'] == name) & (data['Gender'] == 'Мужской')]
        yearly_data = name_data.groupby('Year')['NumberOfPersons'].sum()
        ax1.plot(yearly_data.index, yearly_data.values, marker='o', label=name)
    
    ax1.set_title('Топ-10 мужских имен: изменение популярности по годам')
    ax1.set_xlabel('Год')
    ax1.set_ylabel('Количество человек')
    ax1.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    ax1.grid(True, alpha=0.3)
    
    # График для женских имен
    for name in women_names:
        name_data = data[(data['Name'] == name) & (data['Gender'] == 'Женский')]
        yearly_data = name_data.groupby('Year')['NumberOfPersons'].sum()
        ax2.plot(yearly_data.index, yearly_data.values, marker='o', label=name)
    
    ax2.set_title('Топ-10 женских имен: изменение популярности по годам')
    ax2.set_xlabel('Год')
    ax2.set_ylabel('Количество человек')
    ax2.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('name_trends.png', dpi=300, bbox_inches='tight')
    plt.show()

def main():
    """Основная функция анализа"""
    print("Загрузка данных об именах...")
    
    # Загружаем данные
    all_data, men_data, women_data = load_names_data()
    
    if all_data is None:
        print("Не удалось загрузить данные. Проверьте файлы CSV.")
        return
    
    print(f"Загружено {len(all_data)} записей")
    print(f"Мужские имена: {len(men_data)} записей")
    print(f"Женские имена: {len(women_data)} записей")
    
    # Выполняем анализ
    print("\n1. Создание графика топ-100 популярных имен за весь период...")
    top_100 = top_100_names_overall(all_data)
    
    print("\n2. Создание графиков топ-10 мужских имен по месяцам...")
    top_10_men_by_month(men_data)
    
    print("\n3. Создание графиков топ-10 женских имен по месяцам...")
    top_10_women_by_month(women_data)
    
    print("\n4. Создание графика топ-10 мужских имен за весь период...")
    top_10_men = top_10_men_overall(men_data)
    
    print("\n5. Создание графика топ-10 женских имен за весь период...")
    top_10_women = top_10_women_overall(women_data)
    
    print("\n6. Анализ трендов популярности имен по годам...")
    analyze_name_trends(all_data)
    
    # Выводим статистику
    print("\n=== СТАТИСТИКА ===")
    print("\nТоп-10 мужских имен за весь период:")
    for i, (name, count) in enumerate(top_10_men.items(), 1):
        print(f"{i}. {name}: {count} человек")
    
    print("\nТоп-10 женских имен за весь период:")
    for i, (name, count) in enumerate(top_10_women.items(), 1):
        print(f"{i}. {name}: {count} человек")
    
    print("\nГрафики сохранены в текущей папке:")
    print("- top_100_names.png")
    print("- top_10_men_by_month.png")
    print("- top_10_women_by_month.png")
    print("- top_10_men_overall.png")
    print("- top_10_women_overall.png")
    print("- name_trends.png")

if __name__ == "__main__":
    main()