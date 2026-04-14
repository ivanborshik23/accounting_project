from application.salary import *
from application.db.people import *
import datetime

if __name__ == '__main__':
    print(f"Запуск из dirty_main.py")
    print(f"Дата: {datetime.datetime.now().date()}")
    
    calculate_salary()
    get_employees()