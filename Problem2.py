"""
1. Compute the number of examinations each student has attended for each subject.
2. get all students and subjects combination
3. merge on student_id and subject_name
4. fill nas with 0
5. sort by student_id and subject_name 
"""
import pandas as pd

def students_and_examinations(students: pd.DataFrame, subjects: pd.DataFrame, examinations: pd.DataFrame) -> pd.DataFrame:
    # group by student_id and subject_name and count the number of examinations
    grouped = examinations.groupby(['student_id', 'subject_name']).size().reset_index(name='attended_exams')
    
    # All combinations
    all_id_subjects = students.merge(subjects, how = 'cross')

    # left join to grouped
    id_subjects_count = all_id_subjects.merge(grouped, on=['student_id', 'subject_name'], how = 'left')

    # fill nas
    id_subjects_count['attended_exams'] = id_subjects_count['attended_exams'].fillna(0).astype(int)

    # sort 
    id_subjects_count.sort_values(['student_id', 'subject_name'], inplace=True)

    return id_subjects_count[['student_id', 'student_name', 'subject_name', 'attended_exams']]