import datetime
from application.salary import calculate_salary
from application.accounting_db.people import get_employees



if __name__ == '__main__':
    print(f'Отрабатывает модуль: " {__name__} ". Текущее время: {datetime.datetime.date(datetime.datetime.now())}\n')
    calculate_salary()
    get_employees()
