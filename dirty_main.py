from datetime import date

from application.salary import *
from application.db.people import *

if __name__ == '__main__':
    print(f"Текущая дата: {date.today().strftime('%d.%m.%Y')}")
    calculate_salary()
    get_employees()
