"""
Демонстрационный файл для анализатора газовых заправок
Показывает различные способы использования класса GasStationAnalyzer
"""

from gas_stations_analysis import GasStationAnalyzer
import pandas as pd

def demo_basic_usage():
    """
    Демонстрация базового использования
    """
    print("=== ДЕМОНСТРАЦИЯ БАЗОВОГО ИСПОЛЬЗОВАНИЯ ===")
    
    # Создание анализатора с демонстрационными данными
    analyzer = GasStationAnalyzer()
    
    # Базовый анализ
    print("\n1. Базовая статистика:")
    analyzer.basic_statistics()
    
    return analyzer

def demo_custom_analysis():
    """
    Демонстрация кастомного анализа
    """
    print("\n=== ДЕМОНСТРАЦИЯ КАСТОМНОГО АНАЛИЗА ===")
    
    analyzer = GasStationAnalyzer()
    
    # Пользовательский анализ цен
    print("\n2. Анализ цен по регионам:")
    price_by_region = analyzer.df.groupby('region')[['price_95', 'price_92', 'price_dt']].mean()
    print(price_by_region.round(2))
    
    # Анализ цен по брендам
    print("\n3. Анализ цен по брендам:")
    price_by_brand = analyzer.df.groupby('brand')[['price_95', 'price_92', 'price_dt']].mean()
    print(price_by_brand.round(2))
    
    # Найти самые дешевые заправки
    print("\n4. Топ-3 самых дешевых заправки:")
    analyzer.df['avg_price'] = analyzer.df[['price_95', 'price_92', 'price_dt']].mean(axis=1)
    cheapest = analyzer.df.nsmallest(3, 'avg_price')[['region', 'brand', 'avg_price']]
    print(cheapest.round(2))
    
    return analyzer

def demo_data_filtering():
    """
    Демонстрация фильтрации данных
    """
    print("\n=== ДЕМОНСТРАЦИЯ ФИЛЬТРАЦИИ ДАННЫХ ===")
    
    analyzer = GasStationAnalyzer()
    
    # Фильтрация заправок в Москве
    moscow_stations = analyzer.df[analyzer.df['region'] == 'Москва']
    print(f"\n5. Заправки в Москве: {len(moscow_stations)} штук")
    
    # Фильтрация заправок с автомойкой
    wash_stations = analyzer.df[analyzer.df['services'] == 'Автомойка']
    print(f"6. Заправки с автомойкой: {len(wash_stations)} штук")
    
    # Фильтрация дешевых заправок
    cheap_stations = analyzer.df[analyzer.df['price_95'] < 50]
    print(f"7. Заправки с ценой АИ-95 < 50 руб.: {len(cheap_stations)} штук")
    
    # Комбинированная фильтрация
    moscow_cheap = analyzer.df[(analyzer.df['region'] == 'Москва') & (analyzer.df['price_95'] < 52)]
    print(f"8. Дешевые заправки в Москве: {len(moscow_cheap)} штук")
    
    return analyzer

def demo_advanced_analytics():
    """
    Демонстрация расширенной аналитики
    """
    print("\n=== ДЕМОНСТРАЦИЯ РАСШИРЕННОЙ АНАЛИТИКИ ===")
    
    analyzer = GasStationAnalyzer()
    
    # Анализ размаха цен
    print("\n9. Анализ размаха цен:")
    price_stats = analyzer.df[['price_95', 'price_92', 'price_dt']].describe()
    price_stats.loc['range'] = price_stats.loc['max'] - price_stats.loc['min']
    print(price_stats.round(2))
    
    # Анализ корреляции
    print("\n10. Корреляция между ценами:")
    correlation = analyzer.df[['price_95', 'price_92', 'price_dt']].corr()
    print(correlation.round(3))
    
    # Анализ услуг
    print("\n11. Популярность услуг:")
    services_count = analyzer.df['services'].value_counts()
    print(services_count)
    
    return analyzer

def demo_custom_visualization():
    """
    Демонстрация кастомной визуализации
    """
    print("\n=== ДЕМОНСТРАЦИЯ КАСТОМНОЙ ВИЗУАЛИЗАЦИИ ===")
    
    analyzer = GasStationAnalyzer()
    
    # Создание простой визуализации без сохранения
    import matplotlib.pyplot as plt
    
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    # График 1: Распределение заправок по регионам
    region_counts = analyzer.df['region'].value_counts()
    axes[0].bar(region_counts.index, region_counts.values, color='skyblue', alpha=0.7)
    axes[0].set_title('Количество заправок по регионам')
    axes[0].set_ylabel('Количество')
    axes[0].tick_params(axis='x', rotation=45)
    
    # График 2: Распределение услуг
    services_counts = analyzer.df['services'].value_counts()
    axes[1].pie(services_counts.values, labels=services_counts.index, autopct='%1.1f%%')
    axes[1].set_title('Распределение услуг')
    
    plt.tight_layout()
    plt.show()
    
    print("12. Кастомная визуализация создана")
    
    return analyzer

def run_all_demos():
    """
    Запуск всех демонстраций
    """
    print("ДЕМОНСТРАЦИЯ ВОЗМОЖНОСТЕЙ АНАЛИЗАТОРА ГАЗОВЫХ ЗАПРАВОК")
    print("=" * 60)
    
    # Запуск всех демонстраций
    analyzer1 = demo_basic_usage()
    analyzer2 = demo_custom_analysis()
    analyzer3 = demo_data_filtering()
    analyzer4 = demo_advanced_analytics()
    analyzer5 = demo_custom_visualization()
    
    print("\n" + "=" * 60)
    print("ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА!")
    print("Для запуска полного анализа используйте:")
    print("analyzer = GasStationAnalyzer()")
    print("analyzer.run_complete_analysis()")

if __name__ == "__main__":
    run_all_demos()