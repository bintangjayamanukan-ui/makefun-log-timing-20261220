from os import getenv as g,listdir as l
from re import findall as f
i=g('MAKEFUN_INPUT_DIR','/input');n=l(i)[0]
open(g('MAKEFUN_OUTPUT_DIR','/output')+'/'+n[:-2]+'out','w').write(str(sum(map(int,f('took=(\d{1,30})ms',open(i+'/'+n).read())))))