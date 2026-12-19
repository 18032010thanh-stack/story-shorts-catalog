from pathlib import Path
import shutil
p=Path('extend.py')
s=p.read_text().replace("data['version']='3.2.0'","data['version']='3.2.1'")
s=s.replace("manifest=root/",'''night=root/'NightDesk'
night.mkdir()
for name in ('EP01.md','desk_audio.py','original_music.py','desk_film.py','desk_join.py'):
    shutil.copy(name,night)
for name in ('validate_v4.py','preview.yml'):shutil.copy(Path('kit')/name,night)
for name in ('UPDATE-3.2.1.txt','FIX-VA-KINH-NGHIEM.md'):shutil.copy(Path('kit')/name,root)
(root/'VERSION').write_text('3.2.1\\n')
intro=root/'00-BAT-DAU.md'
intro.write_text('# Countryballs Studio 3.2.1\\n\\nĐọc [hướng dẫn](UPDATE-3.2.1.txt) và [sổ lỗi](FIX-VA-KINH-NGHIEM.md). Dự án mới trong NightDesk. Nội dung dưới dành cho phục hồi.\\n\\n'+intro.read_text().split('## Tôi muốn làm gì?')[1].split('## Quy trình sản xuất')[0]+'\\nBản đồ từ Natural Earth. Các tình huống đều hư cấu.\\n')
guide=skill/'SKILL.md'
guide.write_text(guide.read_text().split('Use the installed copy')[0]+"""Countryballs Studio 3.2.1. Read UPDATE-3.2.1.txt and FIX-VA-KINH-NGHIEM.md at project root before work. Use NightDesk/preview.yml for the v4 episode. Keep dialogue timing, captions, music and territory changes on one clock. Use GitHub-hosted public Actions for rendering. Do not log keys. Stop at PREVIEW. No Shorts, submit or release. Keep the legacy timeline format only for archived projects. Retain two hands independently of headwear and fixed geographic staging.
""")
note(skill/'references/lessons.md',(root/'FIX-VA-KINH-NGHIEM.md').read_text())
cl=root/'CHANGELOG.md'
cl.write_text('# 3.2.1 · Night Desk\\n\\nKiểm tra v4 theo vai, phụ đề theo ký tự, nhạc tự giảm, kiểm tra giọng qua PCM, quy trình preview và sổ sửa lỗi.\\n\\n'+cl.read_text())
for f in (studio/'cinema.py',studio/'world.py',studio/'dialogue.py'):
    f.write_text(f.read_text().replace('3.2.0','3.2.1'))
manifest=root/''')
p.write_text(s)
p.write_text(s.replace("manifest=root/", "from kit.upgrade340 import install\ninstall(root,skill,studio,night)\nmanifest=root/"))
