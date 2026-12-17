from pathlib import Path
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from src.analytics import generate,clean,summarize
from src.dashboard import render_dashboard
def main():
    out=Path('outputs');out.mkdir(exist_ok=True)
    students,raw=generate();events=clean(raw)
    Path('data').mkdir(exist_ok=True)
    students.to_csv('data/students.csv',index=False);raw.to_csv('data/activity_raw.csv',index=False)
    report=summarize(students,events,out/'education.sqlite')
    report.to_csv(out/'by_track.csv',index=False)
    sns.set_theme(style='whitegrid',palette=['#147D92','#8155B5','#DEA54A'])
    fig,ax=plt.subplots(1,2,figsize=(11,4.3))
    sns.barplot(data=report,x='track',y='submission_pct',ax=ax[0],color='#147D92')
    ax[0].set(title='Entregas por trilha',xlabel='',ylabel='Entregas (%)',ylim=(0,100))
    sns.boxplot(data=events.merge(students,on='student_id'),x='track',y='score',ax=ax[1],color='#82BCC5')
    ax[1].set(title='Distribuição das notas válidas',xlabel='',ylabel='Nota (0–100)')
    fig.suptitle('EduPulse | Dados simulados',weight='bold');fig.tight_layout();fig.savefig(out/'dashboard.png',dpi=160);plt.close(fig)
    m={'students':len(students),'raw_rows':len(raw),'clean_rows':len(events),'duplicates_removed':len(raw)-len(events),'valid_scores':int(events.score.notna().sum()),'attendance_pct':round(float(100*events.attendance.mean()),2),'submission_pct':round(float(100*events.submitted.mean()),2)}
    (out/'metrics.json').write_text(json.dumps(m,indent=2))
    render_dashboard(students, events, m, out/'dashboard.html')
    print(m)
if __name__=='__main__':main()
