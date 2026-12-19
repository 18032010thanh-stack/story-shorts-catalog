"""Shared identifiers. Each model has named variants, e.g. phone/USA."""
# model, department, variants (artwork index, label)
MODELS={
 'phone':('tech',{1:'wake',7:'missed',50:'Poland',53:'line2',88:'USA'}),
 'submarine':('military',{8:'dive'}),
 'sandwich':('daily',{9:'lunch',10:'lunch',134:'lunch',136:'lunch',137:'barcode'}),
 'clipboard':('jobs',{11:'plan',13:'register',15:'mini',37:'ticket'}),
 'document':('jobs',{82:'blank',83:'flip',84:'returns',117:'signed',122:'resign'}),
 'clock':('daily',{17:'day',32:'4pm',103:'deadline',121:'zones'}),
 'bank_card':('economy',{25:'deposit',27:'province',75:'checkout',77:'shipping'}),
 'garage':('daily',{38:'open'}),
 'console':('tech',{41:'vote',42:'reject',44:'type',45:'accept',47:'undo',62:'land',65:'vote',66:'hold',68:'error',126:'admin',129:'close'}),
 'microphone':('jobs',{55:'small',57:'left',59:'right'}),
 'photo':('daily',{58:'drop',113:'home',115:'home'}),
 'parcel':('economy',{72:'Poland',81:'Texas',89:'sing'}),
 'truck':('jobs',{74:'Texas'}),
 'scanner':('tech',{91:'laser',96:'laser',138:'laser'}),
 'awning':('jobs',{93:'cafe'}),
 'shirt':('daily',{95:'striped'}),
 'leaf':('country',{111:'Canada'}),
 'globe':('jobs',{124:'world'}),
 'beret':('country',{131:'France'}),
 'medal':('country',{135:'gold'}),
 'sombrero':('country',{79:'Mexico',118:'Mexico',132:'Mexico'}),
 'pencil':('jobs',{16:'write',125:'write'}),
 'ruler':('jobs',{85:'measure'}),
 'music':('daily',{54:'notes',128:'notes'}),
 'lid':('daily',{61:'pop'}),
 'receipt':('economy',{4:'Texas',6:'Texas',29:'help',107:'barcode'})
}
BY_LINE={n:model+'/'+variant for model,(_,variants) in MODELS.items() for n,variant in variants.items()}
ART={name:n for n,name in BY_LINE.items()}
def inventory(department=None,country=None):
    return sorted(name for name,n in ART.items()
                  if (not department or MODELS[name.split('/')[0]][0]==department)
                  and (not country or country in COUNTRIES.get(name,())))
COUNTRIES={'leaf/Canada':['Canada'],'beret/France':['France'],'sombrero/Mexico':['Mexico'],
 'phone/USA':['USA'],'truck/Texas':['USA'],'shirt/striped':['France'],
 'parcel/Poland':['Poland'],'parcel/Texas':['USA'],'receipt/Texas':['USA']}
