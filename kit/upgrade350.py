from pathlib import Path
import shutil,json
def install(root,skill,studio,night):
    kit=Path('kit')
    for f in ('audio350.py','test350.py','quick350.py','fast350.sh','quick350.yml','motion350.py','new_episode.py','director340.py','cast340.py','catalog.py','test340.py','art340.py','production.py','smoke.py','preview.yml'):shutil.copy(kit/f,night)
    shutil.copy(kit/'audio_mix350.py',night/'desk_audio.py')
    shutil.copy(kit/'validate350.py',night/'validate_v4.py')
    shutil.copytree(kit/'scenes',night/'scenes')
    shutil.copy(kit/'film340.py',night/'desk_film.py')
    shutil.copy(kit/'join340.py',night/'desk_join.py')
    for name in ['UPDATE-3.3.0.txt','UPDATE-3.4.0.txt','UPDATE-3.5.0.txt','QUY-TAC.md','PHIEU-CANH.csv']:
        shutil.copy(kit/name,root)
    for file in [root/'VERSION',studio/'library.json',studio/'cinema.py',studio/'world.py',studio/'dialogue.py',root/'00-BAT-DAU.md',skill/'SKILL.md']:
        file.write_text(file.read_text().replace('3.2.1','3.5.0'))
    for file in [root/'00-BAT-DAU.md',skill/'SKILL.md',root/'PROMPT-TIEP-TUC.md',root/'DIRECTOR-GUIDE.md']:
        text=file.read_text()
        pos=text.find('---',3)+3 if text.startswith('---') else 0
        file.write_text(text[:pos]+'\nĐọc QUY-TAC.md và UPDATE-3.5.0.txt trước khi dựng. Quy tắc 3.5.0 thay hướng dẫn cũ nếu có xung đột.\n'+text[pos:])
    for file in (root/'CHANGELOG.md',root/'FIX-VA-KINH-NGHIEM.md',skill/'references/lessons.md'):
        file.write_text('# 3.5.0\n\n'+(kit/'QUY-TAC.md').read_text()+'\n\n'+file.read_text())
