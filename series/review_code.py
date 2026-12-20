import ast,sys,pathlib
folder=pathlib.Path('series')
for name in ['objects','atmosphere','paint']:
    file=folder/(name+'.py')
    if not file.exists():continue
    cnt=0
    for call in ast.walk(ast.parse(file.read_text())):
        if not isinstance(call,ast.Call) or not isinstance(call.func,ast.Name):continue
        limits={'dot':(4,5),'oval':(5,6),'box':(6,7),'rec':(6,7),'path':(2,3),'shape':(2,3),'line':(4,4),'push':(0,4),'end':(0,0),'label':(4,5),'disk':(4,5),'cloud':(4,4)}
        key=call.func.id
        if key not in limits:continue
        a,b=limits[key];cnt+=1
        assert a<=len(call.args)<=b,(file,call.lineno,key,len(call.args))
    print(file,cnt,'draw calls checked')
import symtable
for f in folder.glob('*.py'):
    root=symtable.symtable(f.read_text(),str(f),'exec')
    for block in root.get_children():
        for name in ('navy','gold','red','cyan','paper','box','dot','shape','label'):
            if name in block.get_identifiers() and block.lookup(name).is_global():
                assert name in root.get_identifiers(),(f,name)
