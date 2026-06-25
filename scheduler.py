import schedule
import time
from excel_report import generate_excel_report

def start_scheduler_task():
    schedule.every(1).minutes.do(generate_excel_report)

    return "Scheduler Started Successfully!"