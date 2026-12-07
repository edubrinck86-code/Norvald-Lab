"""Monta dist/ a partir de londres.html: só as imagens usadas, otimizadas, caminhos img/. (23/11/2026)"""
import os,re,glob,shutil
from PIL import Image
R=os.path.dirname(os.path.abspath(__file__));os.chdir(R)
s=open('londres.html').read()
shutil.rmtree('dist',ignore_errors=True);os.makedirs('dist/img/retratos')
for f in sorted(set(re.findall(r'referencias/([A-Za-z0-9_.-]+\.jpg)',s))):
  im=Image.open('referencias/'+f).convert('RGB');w=2000 if f.startswith('bacon') else 1600
  if im.width>w:im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
  im.save('dist/img/'+f,quality=78,optimize=True,progressive=True)
for p in glob.glob('referencias/retratos/*.jpg'):
  Image.open(p).convert('RGB').save('dist/img/retratos/'+os.path.basename(p),quality=80,optimize=True,progressive=True)
s=s.replace('referencias/retratos/','img/retratos/').replace('"referencias/','"img/').replace('url(referencias/','url(img/')
assert 'referencias/' not in s
s=s.replace('<meta name="claude:viewport-fit-sides" content="cover">\n','')
s='<!doctype html>\n<html lang="pt-BR">\n'+s.replace('<title>Casos de Londres</title>','<title>Casos de Londres</title>\n<meta name="description" content="Jogo de dedução vitoriano em português: Londres, 1888. Leia os depoimentos, examine as provas e aponte o culpado.">\n<meta property="og:title" content="Casos de Londres">\n<meta property="og:description" content="Jogo de dedução vitoriano: Londres, 1888.">\n<meta property="og:image" content="img/dore-rua-7-ajustada.jpg">',1)
open('dist/index.html','w').write(s)
open('dist/_headers','w').write('/img/*\n  Cache-Control: public, max-age=604800\n')
print('ok',sum(len(f) for _,_,f in os.walk('dist')),'arquivos')
