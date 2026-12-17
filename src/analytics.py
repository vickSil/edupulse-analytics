from pathlib import Path
import sqlite3
from contextlib import closing
import numpy as np
import pandas as pd

def generate(n=1200, seed=42):
    rng=np.random.default_rng(seed)
    learners=pd.DataFrame({'student_id':range(1,n+1),'track':rng.choice(['Python','Dados','IA'],n),'cohort':rng.choice(['A','B','C'],n)})
    events=pd.DataFrame({'student_id':np.repeat(learners.student_id.to_numpy(),4),'week':np.tile(np.arange(1,5),n)})
    events['attendance']=rng.binomial(1,.82,len(events))
    events['score']=np.clip(rng.normal(64+17*events.attendance,13),0,100).round(1)
    events['submitted']=rng.binomial(1,.85,len(events))
    events.loc[events.submitted.eq(0),'score']=np.nan
    # Intentionally dirty input: repeated records and one invalid score.
    events=pd.concat([events,events.iloc[:12]],ignore_index=True)
    events.loc[20,'score']=130
    return learners,events

def clean(events):
    required={'student_id','week','attendance','score','submitted'}
    if not required.issubset(events.columns): raise ValueError('Colunas obrigatórias ausentes')
    e=events.drop_duplicates(['student_id','week']).copy()
    e['score']=pd.to_numeric(e.score,errors='coerce')
    e.loc[~e.score.between(0,100),'score']=np.nan
    return e

def summarize(learners,events,db):
    with closing(sqlite3.connect(db)) as c, c:
        c.executescript('DROP TABLE IF EXISTS activity; DROP TABLE IF EXISTS students; CREATE TABLE students(student_id INTEGER PRIMARY KEY,track TEXT NOT NULL,cohort TEXT NOT NULL); CREATE TABLE activity(student_id INTEGER NOT NULL REFERENCES students(student_id),week INTEGER NOT NULL,attendance INTEGER NOT NULL,score REAL,submitted INTEGER NOT NULL,PRIMARY KEY(student_id,week));')
        c.execute('PRAGMA foreign_keys=ON')
        c.executemany('INSERT INTO students VALUES (?,?,?)',learners.itertuples(index=False,name=None))
        records=[(int(r.student_id),int(r.week),int(r.attendance),None if pd.isna(r.score) else float(r.score),int(r.submitted)) for r in events.itertuples()]
        c.executemany('INSERT INTO activity VALUES (?,?,?,?,?)',records)
        q="""SELECT s.track, COUNT(*) AS activities, ROUND(100*AVG(a.attendance),2) AS attendance_pct, ROUND(100*AVG(a.submitted),2) AS submission_pct, ROUND(AVG(a.score),2) AS mean_score FROM students s JOIN activity a USING(student_id) GROUP BY s.track ORDER BY s.track"""
        return pd.read_sql_query(q,c)
