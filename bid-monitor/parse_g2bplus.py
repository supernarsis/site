import json,re,sys
out={}
for f in sys.argv[1:]:
    m=json.load(open(f))['markdown']
    for line in m.split('\n'):
        if not re.match(r'\| \d+ \| 26-',line): continue
        c=[x.strip() for x in line.split(' | ')]
        dates=c[1].split('<br>')
        org=c[2].split('<br>')[0]
        t=c[4].split('<br>')[0]
        name,no=t.rsplit('| ',1) if '| ' in t else (t,'')
        name=name.rstrip('\\').strip()
        kind=c[4].split('<br>')[1].split(' ')[0]
        amt=re.sub(r'\*','',c[5].split('<br>')[0])
        out[no.strip()]=dict(no=no.strip(),posted=dates[0],close=dates[1],org=org,name=name,kind=kind,amount=amt,method=c[6].split('<br>')[-1])
print(json.dumps(list(out.values()),ensure_ascii=False,indent=1))
