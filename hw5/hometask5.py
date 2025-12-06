import datetime

# 1. Выведите текущую дату и время
current_datetime = datetime.datetime.now()
print(current_datetime)

# 2. Преобразование строки в объект datetime
date_string = "Feb 25 2020 4:20PM"
datetime_obj = datetime.datetime.strptime(date_string, '%b %d %Y %I:%M%p')
print(datetime_obj)

# 3. Вычтите неделю (7 дней) из заданной даты
given_date = datetime.datetime(2020, 2, 25)
new_date = given_date - datetime.timedelta(days=7)
print(new_date.date())

# 4. Выведите дату в формате "День_недели, день месяца год г."
given_date = datetime.datetime(2020, 2, 25)
# Создаем словарь для перевода дней недели и месяцев на русский
days = ['Понедельник', 'Вторник', 'Среда', 'Четверг', 'Пятница', 'Суббота', 'Воскресенье']
months = ['', 'января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 
          'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря']
day_name = days[given_date.weekday()]
month_name = months[given_date.month]
formatted_date = day_name + ", " + str(given_date.day) + " " + month_name + " " + str(given_date.year) + " г."
print(formatted_date)

# 5. Найдите день недели для заданной даты
given_date = datetime.datetime(2020, 7, 26)
days = ['Понедельник', 'Вторник', 'Среда', 'Четверг', 'Пятница', 'Суббота', 'Воскресенье']
day_of_week = days[given_date.weekday()]
print(day_of_week)

# 6. Прибавьте к заданной дате неделю (7 дней) и 12 часов
given_date = datetime.datetime(2020, 3, 22, 10, 0, 0)
new_datetime = given_date + datetime.timedelta(days=7, hours=12)
print(new_datetime)

# 7. Выведите текущее время в миллисекундах
current_time = datetime.datetime.now()
milliseconds = int(current_time.timestamp() * 1000)
print(milliseconds)

# 8. Преобразуйте datetime в строку
given_date = datetime.datetime(2020, 2, 25)
date_string = given_date.strftime('%Y-%m-%d %H:%M:%S')
print(date_string)

# 9. Вычислите дату через 4 месяца от текущей даты
given_date = datetime.datetime(2020, 2, 25).date()
# Добавляем 4 месяца вручную
year = given_date.year
month = given_date.month + 4
if month > 12:
    year += (month - 1) // 12
    month = ((month - 1) % 12) + 1
future_date = given_date.replace(year=year, month=month)
print(future_date)

# 10. Вычислите количество дней между двумя заданными датами
date_1 = datetime.datetime(2020, 2, 25)
date_2 = datetime.datetime(2020, 9, 17)
days_diff = (date_2 - date_1).days
print(f"{days_diff} дней")