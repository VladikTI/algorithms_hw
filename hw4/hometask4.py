import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Загрузка данных
df = pd.read_csv('sales.csv')

# 1. Чтение и первичная обработка
print("=== 1. Чтение и первичная обработка ===")
print("Первые 5 строк:")
print(df.head())
print("\nИнформация о пропущенных значениях:")
print(df.isna().sum())
print("\nОсновная статистика по числовым столбцам:")
print(df.describe())

# 2. Фильтрация данных
print("\n=== 2. Фильтрация данных ===")
print("Продажи больше 1000:")
high_sales = df[df['sales'] > 1000]
print(high_sales.head())
print(f"Количество записей: {len(high_sales)}")

print("\nЗаписи за определенный период (январь 2023):")
df['date'] = pd.to_datetime(df['date'])
january_2023 = df[(df['date'] >= '2023-01-01') & (df['date'] < '2023-02-01')]
print(january_2023.head())

print("\nФильтрация по нескольким условиям (Москва + продажи > 10000):")
moscow_high_sales = df[(df['city'] == 'Москва') & (df['sales'] > 10000)]
print(moscow_high_sales.head())

# 3. Группировка данных
print("\n=== 3. Группировка данных ===")
print("Суммарные продажи по городам:")
sales_by_city = df.groupby('city')['sales'].sum()
print(sales_by_city)

print("\nСредний чек по категориям товаров:")
avg_check_by_category = df.groupby('category')['price'].mean()
print(avg_check_by_category)

print("\nТоп-5 по объему покупок:")
top_5_volume = df.nlargest(5, 'quantity')[['city', 'category', 'quantity', 'sales']]
print(top_5_volume)

# 4. Работа с NaN
print("\n=== 4. Работа с NaN ===")
df_with_nan = df.copy()
df_with_nan.loc[0:5, 'sales'] = np.nan

print("Данные с пропусками:")
print(df_with_nan.head(10))

print("\nЗаполнение пропусков средним значением:")
mean_sales = df_with_nan['sales'].mean()
df_with_nan['sales'].fillna(mean_sales, inplace=True)
print("После заполнения:")
print(df_with_nan.head(10))

print("\nУдаление строк с пропущенными данными:")
df_clean = df_with_nan.dropna()
print(f"Размер после удаления NaN: {df_clean.shape}")

print("\nСоздание нового столбца на основе существующих:")
df['total_amount'] = df['sales']
print("Новый столбец total_amount:")
print(df[['city', 'sales', 'total_amount']].head())

# 5. Работа с временными рядами
print("\n=== 5. Работа с временными рядами ===")
df['month'] = df['date'].dt.month
df['year'] = df['date'].dt.year
df['quarter'] = df['date'].dt.quarter

print("Извлечение месяца и года:")
print(df[['date', 'year', 'month', 'quarter']].head())

print("\nСкользящее среднее по продажам (окно 7 дней):")
df_sorted = df.sort_values('date')
df_sorted['rolling_avg'] = df_sorted['sales'].rolling(window=7).mean()
print(df_sorted[['date', 'sales', 'rolling_avg']].head(10))

print("\nАгрегирование данных по кварталам:")
quarterly_sales = df.groupby(['year', 'quarter'])['sales'].sum()
print(quarterly_sales)

# 6. Визуализация данных
print("\n=== 6. Визуализация данных ===")

# График продаж по времени
plt.figure(figsize=(12, 6))
daily_sales = df.groupby('date')['sales'].sum()
plt.plot(daily_sales.index, daily_sales.values)
plt.title('Продажи по времени')
plt.xlabel('Дата')
plt.ylabel('Продажи')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('sales_by_time.png')
plt.close()

# Гистограмма распределения продаж
plt.figure(figsize=(10, 6))
plt.hist(df['sales'], bins=30, alpha=0.7)
plt.title('Распределение продаж')
plt.xlabel('Продажи')
plt.ylabel('Частота')
plt.tight_layout()
plt.savefig('sales_distribution.png')
plt.close()

# Корреляционная матрица
plt.figure(figsize=(8, 6))
numeric_cols = ['sales', 'quantity', 'price']
correlation_matrix = df[numeric_cols].corr()
plt.imshow(correlation_matrix, cmap='coolwarm', aspect='auto')
plt.colorbar()
plt.title('Корреляция между показателями')
plt.xticks(range(len(numeric_cols)), numeric_cols)
plt.yticks(range(len(numeric_cols)), numeric_cols)

for i in range(len(numeric_cols)):
    for j in range(len(numeric_cols)):
        plt.text(j, i, f'{correlation_matrix.iloc[i, j]:.2f}', 
                ha='center', va='center')

plt.tight_layout()
plt.savefig('correlation_matrix.png')
plt.close()

print("Графики сохранены: sales_by_time.png, sales_distribution.png, correlation_matrix.png")

# Дополнительная статистика
print("\n=== Дополнительная статистика ===")
print(f"Общий объем продаж: {df['sales'].sum():,}")
print(f"Средний размер покупки: {df['sales'].mean():.2f}")
print(f"Самый активный город по количеству покупок: {df['city'].value_counts().index[0]}")
print(f"Самая популярная категория: {df['category'].value_counts().index[0]}")
print(f"Средняя стоимость товара: {df['price'].mean():.2f}")