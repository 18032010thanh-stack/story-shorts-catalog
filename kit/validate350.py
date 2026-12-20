import sys
from pathlib import Path
from audio350 import validate
if __name__=='__main__':
    bank=validate(Path(sys.argv[1] if len(sys.argv)>1 else '.'))
    print(len(bank.used),'validated cues,',len(bank.ids),'consistent roles')
