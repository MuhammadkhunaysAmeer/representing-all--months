
import datetime


list_of_months = [datetime.date(2025, i, 1).strftime('%B') for i in range(1, 13)]


print(list_of_months)
