from PIL import Image,ImageFilter
import base64,io
a=Image.open('dev/pilotos-folha.png').convert('RGB')
X=[7,126,244,363,482];Y=[6,171];ORD=[7,3,0,4,8,9,2,1,5,6];W,H=107,134
out=[None]*10;sheet=Image.new('RGB',(W*5,H*2))
for k,i in enumerate(ORD):
  c=a.crop((X[k%5],Y[k//5],X[k%5]+W,Y[k//5]+H)).filter(ImageFilter.UnsharpMask(1,90,2)).quantize(128,method=Image.Quantize.MEDIANCUT,kmeans=4,dither=Image.Dither.NONE)
  sheet.paste(c.convert('RGB'),(k%5*W,k//5*H));b=io.BytesIO();c.save(b,'PNG',optimize=True);out[i]=base64.b64encode(b.getvalue()).decode()
sheet.resize((W*15,H*6),0).save('/tmp/pilotos-conferir.png');print([len(o) for o in out],sum(map(len,out)))
nomes=['homem negro','ruiva','moreno','loura','negra','leste asiático','indiana','louro','branco de cabelo preto','branca de cabelo preto']
open('pilotos.js','w').write('// Retratos dos pilotos (107x134): ilustração original gerada no Canva, recortada e reduzida a 128 cores. A posição na lista fica salva no aparelho: novos entram no fim\nwindow.ROSTOS=[\n'+',\n'.join(f'/* {n} */"data:image/png;base64,{o}"' for n,o in zip(nomes,out))+'];\n')
