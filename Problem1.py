"""
1. join employee_uni and name from employees on id
2. return the name and unique_id
"""
import pandas as pd

def replace_employee_id(employees: pd.DataFrame, employee_uni: pd.DataFrame) -> pd.DataFrame:
    return employees.merge(employee_uni, on = 'id', suffixes=('','_uni'), how='left')[['unique_id','name']]