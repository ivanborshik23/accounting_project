import datetime
from application.salary import calculate_salary
from application.db.people import get_employees
from art import tprint

if __name__ == '__main__':
    # Вывод текущей даты
    print(f"Сегодняшняя дата: {datetime.datetime.now().strftime('%d.%m.%Y')}")
    
    # Вызов функций
    calculate_salary()
    get_employees()
    
    # Использование внешнего пакета art
    tprint("ACCOUNTING")