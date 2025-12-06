import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class GasStationAnalyzer:
    """
    Класс для анализа данных газовых заправок
    """
    
    def __init__(self, data_file='gas_stations.csv'):
        """
        Инициализация анализатора
        
        Args:
            data_file (str): Путь к файлу с данными
        """
        self.data_file = data_file
        self.df = None
        self.load_data()
    
    def load_data(self):
        """
        Загрузка данных из CSV файла
        """
        try:
            self.df = pd.read_csv(self.data_file)
            print(f"Данные успешно загружены. Размер: {self.df.shape}")
            print(f"Столбцы: {list(self.df.columns)}")
        except FileNotFoundError:
            print(f"Файл {self.data_file} не найден. Создаю демонстрационные данные...")
            self.create_sample_data()
    
    def create_sample_data(self):
        """
        Создание демонстрационных данных для анализа
        """
        np.random.seed(42)
        n_records = 1000
        
        # Создание демонстрационных данных
        data = {
            'station_id': range(1, n_records + 1),
            'region': np.random.choice(['Москва', 'СПб', 'Екатеринбург', 'Казань', 'Новосибирск'], n_records),
            'brand': np.random.choice(['Газпромнефть', 'Лукойл', 'Роснефть', 'Татнефть', 'Башнефть'], n_records),
            'price_95': np.random.normal(50, 5, n_records).round(2),
            'price_92': np.random.normal(48, 4, n_records).round(2),
            'price_dt': np.random.normal(45, 3, n_records).round(2),
            'lat': np.random.uniform(55.0, 56.0, n_records),
            'lon': np.random.uniform(37.0, 38.0, n_records),
            'services': np.random.choice(['Магазин', 'Кафе', 'Автомойка', 'Шиномонтаж'], n_records),
            'hour_open': np.random.randint(6, 8, n_records),
            'hour_close': np.random.randint(22, 24, n_records)
        }
        
        self.df = pd.DataFrame(data)
        print("Созданы демонстрационные данные")
    
    def basic_statistics(self):
        """
        Базовая статистика по данным
        """
        print("=== БАЗОВАЯ СТАТИСТИКА ===")
        print(f"Общее количество заправок: {len(self.df)}")
        print(f"Регионы: {self.df['region'].unique()}")
        print(f"Бренды: {self.df['brand'].unique()}")
        print("\nСтатистика по ценам:")
        price_columns = ['price_95', 'price_92', 'price_dt']
        print(self.df[price_columns].describe().round(2))
        
        return self.df[price_columns].describe()
    
    def price_analysis(self):
        """
        Анализ цен на топливо
        """
        print("\n=== АНАЛИЗ ЦЕН ===")
        
        # Средние цены по регионам
        price_by_region = self.df.groupby('region')[['price_95', 'price_92', 'price_dt']].mean().round(2)
        print("Средние цены по регионам:")
        print(price_by_region)
        
        # Средние цены по брендам
        price_by_brand = self.df.groupby('brand')[['price_95', 'price_92', 'price_dt']].mean().round(2)
        print("\nСредние цены по брендам:")
        print(price_by_brand)
        
        # Найдем самые дешевые и дорогие заправки
        self.df['avg_price'] = self.df[['price_95', 'price_92', 'price_dt']].mean(axis=1)
        
        cheapest = self.df.nsmallest(5, 'avg_price')[['station_id', 'brand', 'region', 'avg_price']]
        most_expensive = self.df.nlargest(5, 'avg_price')[['station_id', 'brand', 'region', 'avg_price']]
        
        print("\nТоп-5 самых дешевых заправок:")
        print(cheapest)
        print("\nТоп-5 самых дорогих заправок:")
        print(most_expensive)
        
        return price_by_region, price_by_brand
    
    def regional_analysis(self):
        """
        Региональный анализ
        """
        print("\n=== РЕГИОНАЛЬНЫЙ АНАЛИЗ ===")
        
        # Количество заправок по регионам
        stations_by_region = self.df['region'].value_counts()
        print("Количество заправок по регионам:")
        print(stations_by_region)
        
        # Анализ услуг по регионам
        services_by_region = pd.crosstab(self.df['region'], self.df['services'])
        print("\nРаспределение услуг по регионам:")
        print(services_by_region)
        
        return stations_by_region, services_by_region
    
    def create_visualizations(self):
        """
        Создание визуализаций
        """
        print("\n=== СОЗДАНИЕ ВИЗУАЛИЗАЦИЙ ===")
        
        # Настройка стиля
        plt.style.use('seaborn-v0_8')
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('Анализ данных газовых заправок', fontsize=16, fontweight='bold')
        
        # 1. Распределение цен на АИ-95
        axes[0, 0].hist(self.df['price_95'], bins=30, alpha=0.7, color='skyblue', edgecolor='black')
        axes[0, 0].set_title('Распределение цен на АИ-95')
        axes[0, 0].set_xlabel('Цена (руб.)')
        axes[0, 0].set_ylabel('Количество заправок')
        axes[0, 0].grid(True, alpha=0.3)
        
        # 2. Средние цены по регионам
        price_by_region = self.df.groupby('region')['price_95'].mean().sort_values(ascending=True)
        price_by_region.plot(kind='barh', ax=axes[0, 1], color='lightgreen')
        axes[0, 1].set_title('Средние цены АИ-95 по регионам')
        axes[0, 1].set_xlabel('Цена (руб.)')
        axes[0, 1].grid(True, alpha=0.3)
        
        # 3. Распределение заправок по брендам
        brand_counts = self.df['brand'].value_counts()
        axes[1, 0].pie(brand_counts.values, labels=brand_counts.index, autopct='%1.1f%%')
        axes[1, 0].set_title('Распределение заправок по брендам')
        
        # 4. Корреляция между ценами
        price_corr = self.df[['price_95', 'price_92', 'price_dt']].corr()
        sns.heatmap(price_corr, annot=True, cmap='coolwarm', center=0, ax=axes[1, 1])
        axes[1, 1].set_title('Корреляция между ценами на топливо')
        
        plt.tight_layout()
        plt.savefig('gas_stations_analysis.png', dpi=300, bbox_inches='tight')
        print("Графики сохранены в файл 'gas_stations_analysis.png'")
        plt.show()
    
    def generate_report(self):
        """
        Генерация отчета
        """
        print("\n=== ГЕНЕРАЦИЯ ОТЧЕТА ===")
        
        report = []
        report.append("ОТЧЕТ ПО АНАЛИЗУ ДАННЫХ ГАЗОВЫХ ЗАПРАВОК")
        report.append("=" * 50)
        report.append(f"Дата анализа: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append(f"Количество заправок: {len(self.df)}")
        
        # Основная статистика
        stats = self.basic_statistics()
        report.append("\nОСНОВНЫЕ ПОКАЗАТЕЛИ:")
        report.append(f"Средняя цена АИ-95: {self.df['price_95'].mean():.2f} руб.")
        report.append(f"Средняя цена АИ-92: {self.df['price_92'].mean():.2f} руб.")
        report.append(f"Средняя цена ДТ: {self.df['price_dt'].mean():.2f} руб.")
        
        # Региональные лидеры
        cheapest_region = self.df.groupby('region')['price_95'].mean().idxmin()
        expensive_region = self.df.groupby('region')['price_95'].mean().idxmax()
        report.append(f"\nРЕГИОНАЛЬНЫЕ ЛИДЕРЫ:")
        report.append(f"Самые дешевые цены: {cheapest_region}")
        report.append(f"Самые дорогие цены: {expensive_region}")
        
        # Брендовые лидеры
        cheapest_brand = self.df.groupby('brand')['price_95'].mean().idxmin()
        expensive_brand = self.df.groupby('brand')['price_95'].mean().idxmax()
        report.append(f"\nБРЕНДОВЫЕ ЛИДЕРЫ:")
        report.append(f"Самые дешевые цены: {cheapest_brand}")
        report.append(f"Самые дорогие цены: {expensive_brand}")
        
        # Сохранение отчета
        with open('analysis_report.txt', 'w', encoding='utf-8') as f:
            f.write('\n'.join(report))
        
        print("Отчет сохранен в файл 'analysis_report.txt'")
        print("\nКРАТКИЙ ОТЧЕТ:")
        for line in report[:15]:  # Первые 15 строк
            print(line)
        
        return report
    
    def run_complete_analysis(self):
        """
        Запуск полного анализа
        """
        print("Начинаю полный анализ данных газовых заправок...")
        
        # Базовый анализ
        self.basic_statistics()
        
        # Анализ цен
        self.price_analysis()
        
        # Региональный анализ
        self.regional_analysis()
        
        # Визуализация
        self.create_visualizations()
        
        # Генерация отчета
        self.generate_report()
        
        print("\nАнализ завершен!")

def main():
    """
    Основная функция для запуска анализа
    """
    print("АНАЛИЗ ДАННЫХ ГАЗОВЫХ ЗАПРАВОК")
    print("=" * 40)
    
    # Создание экземпляра анализатора
    analyzer = GasStationAnalyzer()
    
    # Запуск полного анализа
    analyzer.run_complete_analysis()

if __name__ == "__main__":
    main()