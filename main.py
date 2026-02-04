import datetime
from application.salary import calculate_salary
from application.BD.people import get_employees

print(f'Отрабатывает модуль: " {__name__} ". Текущее время: {datetime.datetime.date(datetime.datetime.now())}')

if __name__ == '__main__':
    calculate_salary()
    get_employees()
