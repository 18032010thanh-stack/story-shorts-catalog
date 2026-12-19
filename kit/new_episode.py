"""Create a production folder from Markdown with chapter headings and Role: dialogue."""
from pathlib import Path
import argparse,re,json,csv
from cast340 import ROLES,CAST
from catalog import inventory

def create(script,dest):
    source=script.read_text(encoding='utf-8-sig')
    chapters=[]
    rows=[]
    cast={}
    for i,raw in enumerate(source.splitlines(),1):
        line=raw.strip()
        if line.startswith('## '):
            chapters.append(dict(title=line[3:].strip(),lines=[]))
            continue
        if not line or line.startswith(('# ','*','<!--')):continue
        if not chapters and ':' not in line:continue
        role,sep,speech=line.partition(':')
        role=role.strip()
        clean=re.sub(r'\[[^\]]*\]','',speech).strip()
        if not chapters or role not in ROLES or not sep or not clean or '[' in clean or ']' in clean:
            raise ValueError(f'Line {i}: use ## Chapter then supported Role: speech')
        code=ROLES[role]
        cast[code]=dict(name=role,voice_id=None,acting=CAST[code][1:])
        uid=f'C{len(chapters):02}L{len(chapters[-1]["lines"])+1:03}'
        chapters[-1]['lines'].append(uid)
        rows.append(dict(id=uid,role=code,voice=speech.strip(),subtitle=clean))
    if not rows or not all(c['lines'] and c['title'] for c in chapters):raise ValueError('Empty chapter')
    dest.mkdir(parents=True,exist_ok=False)
    for sub in ['voice','scenes','review','timed']:(dest/sub).mkdir()
    def save(name,data):
        (dest/name).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
    (dest/'script.md').write_text(source)
    save('cast.json',cast)
    save('lines.json',rows)
    save('project.json',dict(studio='3.4.0',mode='PREVIEW',matrix=list(range(len(chapters))),chapters=chapters))
    save('available-props.json',inventory())
    with (dest/'direction.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(['cue','role','reaction','camera','prop','territory','sound','notes'])
        for row in rows:w.writerow([row['id'],row['role'],'','','','','',''])
    for j,chapter in enumerate(chapters):
        save(f'scenes/{j}.json',{})
        save(f'voice/{j+1:02}.plan.json',[row for row in rows if row['id'] in chapter['lines']])
    print(len(chapters),'chapters;',len(rows),'cues;',len(cast),'roles')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('script',type=Path)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    create(args.script,args.output)
