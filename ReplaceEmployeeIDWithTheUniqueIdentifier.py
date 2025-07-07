# Problem 1 : Replace Employee ID with the Unique Identifier(	https://leetcode.com/problems/replace-employee-id-with-the-unique-identifier/)

import pandas as pd

def replace_employee_id(employees: pd.DataFrame, employee_uni: pd.DataFrame) -> pd.DataFrame:
    df = pd.merge(employee_uni, employees, how='right')[['unique_id', 'name']]
    return df