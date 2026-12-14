import sys,json,csv,re,urllib.request
sys.path.insert(0,'/home/user/Denemeler/yedekler'); from fk import *
F="""110 123 263 285 296 305 314 324 374 375 478 488 502 604 606 896 1047 1127 1156 1175 1231 1271 1289 1337 1350 1354 1416 1447 1498 1674 1675 1688 1816 1844 1890 1920 1933 1934 1935 1987 2090 2091 2092 2153 2177 2179 2200 2204 2205 2224 2228 2245 2303 2360 2434 2436 2440 2483 2634 2711 2856 2937 2965 2997 3042 3083 3087 3143 3498 3596 4405 4410 4658 4786 4828 4898 4960 4961 5004 5047 5208 5257""".split()
r=g('/nushalar/?page_size=2000'); nus=r['results']
while r.get('next'):
    r=json.load(urllib.request.urlopen(urllib.request.Request(r['next'],headers=H))); nus+=r['results']
json.dump(nus,open('nushalar.json','w'),ensure_ascii=False)
R={r[1].replace('Fatih ','').replace('/M',''):r for r in csv.reader(open('/home/user/Denemeler/yazma_katalog_eslesme.csv',encoding='utf-8-sig'))}
need=set()
for f in F:
    ids=re.findall(r'#(\d+)',R[f][7]); need|=set(map(int,ids))
for n in nus:
    m=re.match(r'\s*0*(\d+)',n['koleksiyon_numarasi'] or '')
    if (n['koleksiyon'] or {}).get('isim')=='Fatih' and m and m.group(1) in F and n['kayit']: need.add(n['kayit']['id'])
K={i:g(f'/kayitlar/{i}/') for i in sorted(need)}
json.dump(K,open('kayitlar.json','w'),ensure_ascii=False)
print(len(nus),len(K))
