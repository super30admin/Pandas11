# Pandas11

1 Problem 1 : Replace Employee ID with the Unique Identifier(	https://leetcode.com/problems/replace-employee-id-with-the-unique-identifier/)

-----------------------------------------------
rite a solution to show the unique ID of each user, If a user does not have a unique ID replace just show null.

Return the result table in any order.

The result format is in the following example.


------------------------------------------------
import pandas as pd

def replace_id(employee: pd.DataFrame, unique_ids: pd.DataFrame) -> pd.DataFrame:
    merged = employee.merge(unique_ids, on='id', how='left')
    return merged[['unique_id', 'name']].rename(columns={'unique_id': 'id'})


------------------------------------------------

2 Problem 2 : Students and Examinations	(https://leetcode.com/problems/students-and-examinations/ )
-----------------------------------------------
rite a solution to find the number of times each student attended each exam.

Return the result table ordered by student_id and subject_name.

The result format is in the following example.

 


------------------------------------------------
import pandas as pd

def students_examinations(students: pd.DataFrame, exams: pd.DataFrame) -> pd.DataFrame:
    merged = students.merge(exams, left_on='id', right_on='student_id', how='left')
    return merged[['name', 'score']].sort_values(['score', 'name'])


------------------------------------------------
