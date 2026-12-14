import json,csv,re,collections
F="""110 123 263 285 296 305 314 324 374 375 478 488 502 604 606 896 1047 1127 1156 1175 1231 1271 1289 1337 1350 1354 1416 1447 1498 1674 1675 1688 1816 1844 1890 1920 1933 1934 1935 1987 2090 2091 2092 2153 2177 2179 2200 2204 2205 2224 2228 2245 2303 2360 2434 2436 2440 2483 2634 2711 2856 2937 2965 2997 3042 3083 3087 3143 3498 3596 4405 4410 4658 4786 4828 4898 4960 4961 5004 5047 5208 5257""".split()
K={int(k):v for k,v in json.load(open('kayitlar.json')).items()}
nus=json.load(open('nushalar.json'))
R={r[1].replace('Fatih ','').replace('/M',''):r for r in csv.reader(open('/home/user/Denemeler/yazma_katalog_eslesme.csv',encoding='utf-8-sig'))}
by=collections.defaultdict(list)
for n in nus:
    m=re.match(r'\s*0*(\d+)',n['koleksiyon_numarasi'] or '')
    if (n['koleksiyon'] or {}).get('isim')=='Fatih' and m and n['kayit']: by[m.group(1)].append((n['koleksiyon_numarasi'],n['kayit']['id']))
src=lambda k:k['kaynak']['id']
out=[]
for f in F:
    r=R[f]; ids=[int(x) if x!='—' else None for x in re.findall(r'#(\d+)|(—)',r[7]) and [a or b for a,b in re.findall(r'#(\d+)|(—)',r[7])]]
    fid,hid=ids
    now=[i for _,i in by.get(f,[])]
    chg=[i for i in now if i not in (fid,hid)]
    fk=K.get(fid) if fid else None; hk=K.get(hid) if hid else None
    vf=fk['vakif']['isim'] if fk and fk['vakif'] else ''
    vh=hk['vakif']['isim'] if hk and hk['vakif'] else ''
    m=re.search(r'Vakf-ı ([^.]+)\.',r[5]); vtxt=m.group(1).strip() if m else ''
    eser=(fk or hk)['kitap_set'][0]['isim'] if (fk or hk) and (fk or hk)['kitap_set'] else ''
    vs=[v for v in (vf,vh) if v and v!='[bilgi yok]']
    out.append(dict(f=f,eser=eser,vf=vf,vh=vh,vtxt=vtxt,fref=r[2],href=r[4],fid=fid,hid=hid,nus=[x for x,_ in by.get(f,[])],chg=chg,not_=r[8],
        sec=(fk or {}).get('bolum_basligi','')))
json.dump(out,open('vakif_tablo.json','w'),ensure_ascii=False,indent=1)
for o in out: print(o['f'],'|',o['eser'][:35],'|F:',o['vf'],'|H:',o['vh'],'|txt:',o['vtxt'],'|chg',o['chg'],o['nus'])
