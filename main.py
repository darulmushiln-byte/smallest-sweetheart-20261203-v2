import json,os,re
m={'hap':'yay','sad':'hug','tir':'nap','anx':'calm','ang':'vent','exc':'hype','lon':'alone','bor':'game'}
w=re.compile(r'\w+').findall
def n(s):return[x for x in w(s)if x[0].isupper()]
f=os.listdir('/input')[0]
a,b,h,s=json.load(open('/input/'+f)).values()
u=[x[6:]for x in h if x[5]==' ']
p=[x[11:]for x in h if x[5]!=' ']
g={x.lower()for x in w(s)if len(x)>2}
r=[]
for x in u:
 if any(y.lower()in g for y in w(x)):
  for z in n(x):
   if z not in r:r.append(z)
t=a+','+m[b[:3]]+'!'
if r:t+='I remember '+' and '.join(r)+'.'
if p and w(t.lower())==w(p[-1].lower()):t+='again.'
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':t,'remember':['mentioned '+x for x in n(s)]})+'\n')
