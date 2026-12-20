"""Create an episode planning folder. Uses the existing Studio 3.5.0 scaffolder."""
from pathlib import Path
import argparse,sys,shutil,json,tempfile
here=Path(__file__).resolve().parent
engine=here/'tools'
if not engine.is_dir():engine=here.parent/'kit'
sys.path.insert(0,str(engine))
from new_episode import create

def prepare(script,dest):
    dest=dest.absolute()
    if dest.exists() or dest.is_symlink():raise FileExistsError(f'Choose a new folder: {dest}')
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        draft=Path(tmp)/'draft'
        create(script,draft)
        shutil.copytree(here/'templates',draft/'production')
        for f in (draft/'production').glob('*.csv'):
            f.write_text(f.read_text(encoding='utf-8-sig').replace('EP02,',dest.name+','),encoding='utf-8-sig')
        p=draft/'project.json'
        project=json.loads(p.read_text())
        project['episode']=dest.name
        project['productionStage']='preproduction'
        p.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n')
        draft.rename(dest)
    print('Preproduction only. No audio generation, rendering or publishing.')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('script',type=Path)
    ap.add_argument('output',type=Path)
    args=ap.parse_args()
    prepare(args.script,args.output)
