# Problem 2 : Students and Examinations	(https://leetcode.com/problems/students-and-examinations/ )

import pandas as pd

def students_and_examinations(students: pd.DataFrame, subjects: pd.DataFrame, examinations: pd.DataFrame) -> pd.DataFrame:
    st_sub = pd.merge(students, subjects, how = 'cross')
    exam = examinations.groupby(['student_id', 'subject_name']).size().reset_index(name='attended_exams')
    df = pd.merge(st_sub, exam, how='left')
    df['attended_exams'].fillna(0, inplace=True)
    return df.sort_values(by=['student_id', 'subject_name'])