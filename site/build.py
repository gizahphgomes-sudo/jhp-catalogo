"""Gera index.html + img/ a partir de ../feed.csv (fonte única do catálogo).
Uso: cd site && python3 build.py  → depois enviar index.html e img/ ao Netlify (jhpersonalizadoslz)."""
import csv, json, os, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
items = []
os.makedirs(os.path.join(HERE, 'img'), exist_ok=True)
for r in csv.DictReader(open(os.path.join(ROOT, 'feed.csv'), encoding='utf-8')):
    f = r['image_link'].rsplit('/', 1)[-1]
    shutil.copy(os.path.join(ROOT, 'fotos', f), os.path.join(HERE, 'img', f))
    items.append({'id': r['id'], 'n': r['title'], 'd': r['description'], 'p': float(r['price'].split()[0]), 'i': 'img/' + f, 'c': r['product_type']})
shutil.copy(os.path.join(HERE, 'static', 'logo.webp'), os.path.join(HERE, 'img', 'logo.webp'))
shutil.copy(os.path.join(HERE, 'static', 'icon.png'), os.path.join(HERE, 'icon.png'))
tpl = open(os.path.join(HERE, 'tpl.html'), encoding='utf-8').read()
open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(tpl.replace('__ITEMS__', json.dumps(items, ensure_ascii=False)))
print(len(items), 'produtos')
