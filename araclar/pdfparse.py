import re,json,sys
T=open('pdf/a.txt').read().split('\n')
HEAD=re.compile(r"^\s*(?:[A-Z]\.\s*)?(.+?)[’'](?:n[ıiuü]n|[ıiuü]n|n[ıi]n) Vakfettiği Ciltler\s*$")
cur=None; grp=None; E={}; last=None
end=max(i for i,l in enumerate(T) if 'SÜYEK, Fatih' in l and i<4000)
for i,l in enumerate(T[2040:end+40],2041):
    s=l.strip()
    if 'Sadece Fenârî' in s: grp='Sadece Fenârî'
    elif 'Hem Fenârî Kataloğu Hem' in s: grp='Her iki katalog'
    elif 'Sadece Hacıhasanzâde Kataloğu' in s and 'Bulunan' in s: grp='Sadece Hacıhasanzâde'
    if 'Eşleştirilemeyen Ciltler' in s: cur='Eşleştirilemeyen'; continue
    if 'Vâkıfı Bilinmeyen Ciltler' in s: cur='Vâkıfı bilinmeyen'; continue
    m=HEAD.match(l)
    if m: cur=m.group(1).strip(); continue
    m=re.search(r'\d+\.\s*SÜYEK, Fatih, nr\. ([0-9/A-Za-z]+)\.?\s*(.*)',l)
    if m:
        no=m.group(1).rstrip('.'); last=dict(no=no,vakif=cur,grup=grp,metin=m.group(2).strip(),line=i)
        E.setdefault(no,[]).append(last); continue
    if last and s.startswith('(') and 'bedel' in s: last['metin']+=' '+s
    elif last and last['metin'].endswith(',') : last['metin']+=' '+s
json.dump(E,open('kitap_liste.json','w'),ensure_ascii=False,indent=1)
print(sum(len(v) for v in E.values()))
import collections; print(collections.Counter(x['vakif'] for v in E.values() for x in v))
