import os,re
i=os.getenv('MAKEFUN_INPUT_DIR','/input');n=os.listdir(i)[0]
with open(i+'/'+n)as s:t=s.read()
with open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+n[:-2]+'out','w')as s:s.write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',t)))))