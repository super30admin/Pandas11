# Replace Employee ID with the Unique Identifier

import pandas as pd
import numpy as np

def replace_employee_id(employees: pd.DataFrame, employee_uni: pd.DataFrame) -> pd.DataFrame:
    df = employees.merge(employee_uni, how = 'left', left_on = 'id', right_on = 'id')
    df = df[['unique_id', 'name']]
    df = df.replace({np.nan: None})
    print(df)
    return df

data = [[1, 'Alice'], [7, 'Bob'], [11, 'Meir'], [90, 'Winston'], [3, 'Jonathan']]
employees = pd.DataFrame(data, columns=['id', 'name']).astype({'id':'int64', 'name':'object'})
data = [[3, 1], [11, 2], [90, 3]]
employee_uni = pd.DataFrame(data, columns=['id', 'unique_id']).astype({'id':'int64', 'unique_id':'int64'})

replace_employee_id(employees, employee_uni)