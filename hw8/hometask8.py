import pandas as pd
import numpy as np
from geopy.distance import geodesic
import glob
import os

def calculate_distance(lat1, lon1, lat2, lon2):
    """Вычисляет расстояние между двумя точками в километрах"""
    # Проверяем на NaN значения
    if pd.isna(lat1) or pd.isna(lon1) or pd.isna(lat2) or pd.isna(lon2):
        return 0
    if lat1 == lat2 and lon1 == lon2:
        return 0
    return geodesic((lat1, lon1), (lat2, lon2)).kilometers
    
def calculate_direction(lat1, lon1, lat2, lon2):
    """Вычисляет направление движения в градусах"""
    # Проверяем на NaN значения
    if pd.isna(lat1) or pd.isna(lon1) or pd.isna(lat2) or pd.isna(lon2):
        return 0
    if lat1 == lat2 and lon1 == lon2:
        return 0
    
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    
    # Вычисляем угол в градусах относительно севера
    angle = np.degrees(np.arctan2(dlon, dlat))
    # Нормализуем до диапазона 0-360
    direction = (angle + 360) % 360
    
    return direction

def process_gps_file(filename):
    """Обрабатывает один GPS файл"""
    df = pd.read_csv(filename)
    
    # Заполняем NaN значения
    df = df.dropna(subset=['timestamp'])
    df['lat'] = df['lat'].ffill()
    df['lon'] = df['lon'].ffill()
    
    # Инициализируем новые столбцы
    df['distant'] = 0.0
    df['speed'] = 0.0
    df['direction'] = 0.0
    
    # Вычисляем для каждой точки (кроме первой)
    for i in range(1, len(df)):
        # Расстояние между текущей и предыдущей точкой
        distance = calculate_distance(
            df.iloc[i-1]['lat'], df.iloc[i-1]['lon'],
            df.iloc[i]['lat'], df.iloc[i]['lon']
        )
        df.iloc[i, df.columns.get_loc('distant')] = distance
        
        # Время между точками в часах (берем абсолютное значение)
        time_diff = abs(df.iloc[i]['timestamp'] - df.iloc[i-1]['timestamp']) / 3600
        
        # Скорость (км/ч) - исключаем нереалистичные значения
        if time_diff > 0:
            speed = distance / time_diff
            # Ограничиваем максимальную скорость 300 км/ч (разумный предел для транспорта)
            if speed > 300:
                speed = 0
        else:
            speed = 0
        df.iloc[i, df.columns.get_loc('speed')] = speed
        
        # Направление движения
        direction = calculate_direction(
            df.iloc[i-1]['lat'], df.iloc[i-1]['lon'],
            df.iloc[i]['lat'], df.iloc[i]['lon']
        )
        df.iloc[i, df.columns.get_loc('direction')] = direction
    
    return df

def analyze_gps_data(df):
    """Анализирует GPS данные"""
    # Исключаем первую точку, где нет данных о движении
    moving_data = df[1:].copy()
    
    analysis = {
        'total_points': len(df),
        'moving_points': len(moving_data),
        'avg_speed': moving_data['speed'].mean(),
        'max_speed': moving_data['speed'].max(),
        'total_distance': df['distant'].sum(),
        'avg_direction': moving_data['direction'].mean()
    }
    
    return analysis

def main():
    # Находим все файлы data_*.csv в папке DZ7
    data_files = glob.glob(os.path.join('DZ7', 'data_*.csv'))
    data_files.sort()
    
    print("Обработка GPS треков...")
    print(f"Найдено файлов: {len(data_files)}")
    
    all_results = {}
    
    for filename in data_files:
        print(f"\nОбработка файла: {os.path.basename(filename)}")
        
        # Обрабатываем файл
        df = process_gps_file(filename)
        
        # Анализируем данные
        analysis = analyze_gps_data(df)
        
        # Сохраняем результаты
        file_key = os.path.basename(filename).replace('.csv', '')
        all_results[file_key] = {
            'dataframe': df,
            'analysis': analysis
        }
        
        # Выводим результаты анализа
        print(f"  Всего точек: {analysis['total_points']}")
        print(f"  Точек движения: {analysis['moving_points']}")
        print(f"  Средняя скорость: {analysis['avg_speed']:.2f} км/ч")
        print(f"  Максимальная скорость: {analysis['max_speed']:.2f} км/ч")
        print(f"  Общее расстояние: {analysis['total_distance']:.2f} км")
        print(f"  Среднее направление: {analysis['avg_direction']:.1f}°")
        
        # Сохраняем обработанный файл
        output_filename = f"DZ7/processed_{os.path.basename(filename)}"
        df.to_csv(output_filename, index=False)
        print(f"  Сохранено в: {output_filename}")
    
    # Общая статистика по всем файлам
    print("\n" + "="*50)
    print("ОБЩАЯ СТАТИСТИКА ПО ВСЕМ ТРЕКАМ:")
    print("="*50)
    
    total_points = sum(result['analysis']['total_points'] for result in all_results.values())
    total_moving_points = sum(result['analysis']['moving_points'] for result in all_results.values())
    total_distance = sum(result['analysis']['total_distance'] for result in all_results.values())
    
    all_speeds = []
    for result in all_results.values():
        moving_data = result['dataframe'][1:]
        all_speeds.extend(moving_data['speed'].tolist())
    
    avg_speed_all = np.mean(all_speeds) if all_speeds else 0
    max_speed_all = max(all_speeds) if all_speeds else 0
    
    print(f"Всего треков: {len(all_results)}")
    print(f"Всего точек: {total_points}")
    print(f"Точек движения: {total_moving_points}")
    print(f"Общее расстояние: {total_distance:.2f} км")
    print(f"Средняя скорость (общая): {avg_speed_all:.2f} км/ч")
    print(f"Максимальная скорость (общая): {max_speed_all:.2f} км/ч")

if __name__ == "__main__":
    main()