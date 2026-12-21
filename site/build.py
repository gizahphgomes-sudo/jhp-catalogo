import json
items=json.load(open('items.json'))
tpl=open('tpl.html').read()
open('index.html','w').write(tpl.replace('__ITEMS__',json.dumps(items,ensure_ascii=False)))
