"""Run from inside studio/ on GitHub Actions, in its own process."""
import sys,runpy,os
from pathlib import Path
assert os.environ['RUNNER_ENVIRONMENT']=='github-hosted'
import cinema
cinema.movie=lambda *args:None
sys.argv=['desk_film.py','0']
film=runpy.run_path('desk_film.py')
draw=film['draw']
for n,sc,c,a,b,_ in film['lines']:
    for pct in (.12,.5,.88) if n in film['props'] else (.5,):
        try:draw(round(30*(a+(b-a)*pct)),3,480)
        except Exception as exc:raise RuntimeError(f'Chapter {sc}, cue {n}, phase {pct}') from exc
for t in [*film['times'],film['reset'],film['pac']]:
    for dt in (-.18,0,.35):
        draw(round(30*(t+dt)),3,640)
from catalog import ART
import art340
for name in ART:
    for p in (.12,.5,.88):
        surface=cinema.s.Surface(480,480)
        cinema.m.g=surface.getCanvas()
        cinema.m.g.translate(240,240)
        art340.draw_model(name,1.23,p)
        assert cinema.m.g.getSaveCount()==1,name
print('Smoke OK:',len(film['lines']),'lines,',len(film['props']),'prop cues')
