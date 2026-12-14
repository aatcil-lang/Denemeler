import json,csv,collections
from openpyxl import Workbook
from openpyxl.styles import Alignment,Font,PatternFill
from openpyxl.utils import get_column_letter
O=json.load(open('vakif_tablo.json'))
N={
'1354':("II. Mehmed","Açıklamalı",
        "Fenârî bu cildi II. bölümde, Yegânî Ahmed Çelebi'nin kayıp kitaplara bedel olarak verdiği kitaplar arasında sayıyor. Hacıhasanzâde ise “Vakf-ı Sultânî. Bedel-i Yegânî” diyor. Yani iki katalog çelişmiyor: kitap, Sultânî vakfına Yegânî'nin bedeli olarak girmiş."),
'4961':("Belirsiz (Musannifek / Hatîbzâde)","Kontrol",
        "İki katalog farklı vâkıf veriyor. Varak sayısı (473) iki katalogda aynı. Fenârî kaydı “bi-hattı … Musannifek” diyor. Hacıhasanzâde kaydı ise “hûb hatla, Vakf-ı Hatîbzâde” diyor. Yazmanın kendisine bakılmalı."),
'2436':(None,"Kontrol",
        "Veritabanında Fatih 2436 nüshası Hacıhasanzâde 52b [87] (Fusûlü’l-İmâdî, Vakf-ı Kādîzâde) kaydına bağlı. Önceki listenizdeki katalog referansı ise Fatih 4828'e (Vakf-ı Sultânî) aitti."),
'263':(None,"Kontrol",
        "Veritabanında Fatih 263 nüshası yok. Vâkıf, listenizde 263 için verilen ve 2634 ile aynı olan katalog referansından alındı (Ravzatü’l-Envâr, Vakf-ı Sultânî). 263 ile 2634 karışmış olabilir."),
'478':(None,"Kontrol",
        "Vâkıf, veritabanındaki nüsha bağından alındı (Hacıhasanzâde 43a [82], Tefsîru’l-Vasît 2. cilt). Önceki listenizdeki referans (77b [24]) Fatih 4786'ya aitti."),
'285':(None,"Açıklamalı",
        "Vâkıf, veritabanındaki nüsha bağından alındı (Fenârî 49b [3] ve Hacıhasanzâde 43b [98], Tefsîr-i Sûre-i Yûsuf)."),
'1289':(None,"Açıklamalı",
        "Veritabanında iki Fatih 1289 nüshası var. 1289M, Hâşiye-i Şerh-i Adud kaydına bağlı (vâkıfı Âlâiyyeli Muhyiddîn); önceki listeniz bunu veriyordu ve tabloya bu alındı. 1289-001 ise başka bir kayda bağlı: Fenârî 40b [4], vâkıfı Mevlânâ Hatîbzâde. Klasörün hangisi olduğu kontrol edilmeli."),
}
H=["Fatih nr.","Eser (veritabanı)","Vâkıf","Fenârî'ye göre vâkıf","Hacıhasanzâde'ye göre vâkıf","Hacıhasanzâde metnindeki ibare","Fenârî varak [sıra]","Hacıhasanzâde varak [sıra]","Veritabanı kayıt no (F / H)","Durum","Not"]
rows=[]
for o in O:
    vs=[v for v in (o['vf'],o['vh']) if v and v!='[bilgi yok]']
    if not vs: v,d="—","Bulunamadı"
    elif len(set(vs))==1: v,d=vs[0],("İki katalog tutarlı" if len(vs)==2 else "Tek katalog")
    else: v,d=" / ".join(vs),"Kontrol"
    note=""
    if o['f'] in N:
        nv,d,note=N[o['f']]; v=nv or v
    ibare=("Vakf-ı "+o['vtxt']) if o['vtxt'] else ""
    rows.append([int(o['f']),o['eser'].rstrip('.'),v,o['vf'] or "—",o['vh'] or "—",ibare,o['fref'],o['href'],
                 f"{'#'+str(o['fid']) if o['fid'] else '—'} / {'#'+str(o['hid']) if o['hid'] else '—'}",d,note])
wb=Workbook(); ws=wb.active; ws.title="Vâkıflar"; ws.append(H)
for r in rows: ws.append(r)
for i,w in enumerate([9,42,32,26,28,26,11,13,16,18,70],1): ws.column_dimensions[get_column_letter(i)].width=w
for c in ws[1]: c.font=Font(bold=True); c.fill=PatternFill("solid",fgColor="DDE4EE"); c.alignment=Alignment(wrap_text=True,vertical="center")
warn=PatternFill("solid",fgColor="FCE8C8"); info=PatternFill("solid",fgColor="FFF6D5")
for row in ws.iter_rows(min_row=2):
    for c in row: c.alignment=Alignment(wrap_text=True,vertical="top")
    if row[9].value=="Kontrol":
        for c in row: c.fill=warn
    elif row[9].value=="Açıklamalı":
        for c in row: c.fill=info
ws.freeze_panes="B2"; ws.auto_filter.ref=ws.dimensions
# özet sayfası
s=wb.create_sheet("Özet"); s.append(["Vâkıf","Cilt sayısı"])
cnt=collections.Counter(r[2] for r in rows)
for k,n in cnt.most_common(): s.append([k,n])
s.append(["Toplam",len(rows)])
s.column_dimensions['A'].width=60; s.column_dimensions['B'].width=12
for c in s[1]: c.font=Font(bold=True)
s[f"A{s.max_row}"].font=Font(bold=True); s[f"B{s.max_row}"].font=Font(bold=True)
wb.save('/home/user/Denemeler/fatih_82_cilt_vakiflar.xlsx')
for k,n in cnt.most_common(): print(n,k)
print(collections.Counter(r[9] for r in rows))
