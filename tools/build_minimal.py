# Baut site/minimal/index.html aus tools/minimal_index.src.html (Version + Social-Icons der Technik-Fassung)
import os,re
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V='9'
src=open(f'{B}/tools/minimal_index.src.html').read()
idx=open(f'{B}/site/index.html').read()
a=idx.find('<div class="social"'); b=idx.find('</div>',a)+6
social=re.sub(r'\s*\n\s*','',idx[a:b])
out=src.replace('@V@',V).replace('@SOCIAL@',social)
open(f'{B}/site/minimal/index.html','w').write(out)
print('ok',len(out))
