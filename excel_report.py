import pandas as pd

def generate_excel_report(save_path):
    data = {
        "Name": ["Ali", "Ahmed", "Sara", "Noor"],
        "Department": ["IT", "HR", "Finance", "Marketing"],
        "Salary": [80000, 60000, 75000, 70000]
    }

    df = pd.DataFrame(data)

    file_name = "employee_report.xlsx"
    df.to_excel(file_name, index=False)

    return f"Excel report generated: {file_name}"