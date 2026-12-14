import json
from openpyxl import load_workbook
from openpyxl.styles import Alignment,Font,PatternFill
import collections
E=json.load(open('kitap_liste.json'))
P='/home/user/Denemeler/fatih_82_cilt_vakiflar.xlsx'
wb=load_workbook(P); ws=wb['Vâkıflar']
ws.insert_cols(4,2)
ws.cell(1,4,"Basılı katalogdaki vâkıf başlığı (Aralık 2026)"); ws.cell(1,5,"Basılı katalogdaki kayıt")
for c in (4,5):
    h=ws.cell(1,c); h.font=Font(bold=True); h.fill=PatternFill("solid",fgColor="DDE4EE"); h.alignment=Alignment(wrap_text=True,vertical="center")
ws.column_dimensions['D'].width=24; ws.column_dimensions['E'].width=34
for col,w in zip('FGHIJKLM',[26,28,26,11,13,16,18,80]): ws.column_dimensions[col].width=w
U={
'4961':("Mevlânâ Musannifek","Basılı katalogla çözüldü",
 "Basılı katalog bu cildi Musannifek'in vakfettiği ciltler arasında sayıyor (FK.VI.F.13, 45b; HK.II.H.21, 57a). Hacıhasanzâde kataloğunun metninde ise “hûb hatla … Vakf-ı Hatîbzâde” yazıyor. Bu fark kitapta açıklanmamış."),
'2436':(None,"Basılı katalogla çözüldü",
 "Basılı katalog veritabanıyla aynı: Kadızâde, HK.II.E.87, 52b (Fusûlü’l-İmâdî). Fenârî'de kaydı yok. Önceki listenizdeki 30b [64] / 35a [62] referansı 4828'e aitti."),
'478':(None,"Basılı katalogla çözüldü",
 "Basılı katalog veritabanıyla aynı: Kadızâde, HK.II.B.82, 43a. Önceki listenizdeki 77b [24] referansı 4786'ya aitti."),
'285':(None,"Basılı katalogla çözüldü",
 "Basılı katalog veritabanıyla aynı: Mişeved Acem, FK.VIII.3, 49b; HK.II.B.98, 43b."),
'1354':(None,"Basılı katalogla çözüldü",
 "Basılı katalog bu cildi Fatih Sultan Mehmed'in ciltleri arasında sayıyor ve “Yegani Ahmed Çelebi’nin bedel verdiği nüsha” notunu düşüyor. Fenârî'de II. bölümde (Yegânî), Hacıhasanzâde'de “Vakf-ı Sultânî. Bedel-i Yegânî” olarak geçiyor."),
'263':(None,"Kontrol",
 "Sorun sürüyor. Basılı katalog 263'ü ve 2634'ü aynı katalog kaydına bağlıyor (FK.I.J.26, 33b). 263'te HK referansı “HK.I.A.3, 37b”, 2634'te “HK.I.J.3, 37b” yazılmış; 37b'deki kayıt I.J bölümünde olduğundan “I.A” baskı hatası olmalı. Vâkıf her iki durumda Fatih Sultan Mehmed, ama iki nüsha aynı kayda bağlanamaz. Veritabanında Fatih 263 nüshası da yok."),
'1289':(None,"Kontrol",
 "Basılı katalog iki ayrı nüsha veriyor: nr. 1289 → Hatibzâde (FK.V.C.4, 40b; HK.II.D.60, 48a); nr. 1289/M → Alaiyeli Muhyiddin (FK.VII.C.3, 47a; HK.II.D.59, 48a). Tabloda, önceki listenizdeki gibi 1289/M esas alındı. Klasör “Fatih-1289” olduğu için hangisinin kastedildiği kontrol edilmeli; düz 1289 ise vâkıf Hatîbzâde olur."),
}
fill={"Kontrol":"FCE8C8","Basılı katalogla çözüldü":"E3F1DF"}
for r in range(2,ws.max_row+1):
    f=str(ws.cell(r,1).value)
    hits=E.get(f,[]) if f!='1289' else E.get('1289/M',[])+E.get('1289',[])
    ws.cell(r,4," / ".join(f"{x['vakif']}"+(f" ({x['no']})" if f=='1289' else "") for x in hits) or "—")
    ws.cell(r,5," / ".join(f"nr. {x['no']}. {x['metin']}" for x in hits) or "—")
    if f in U:
        v,d,n=U[f]
        if v: ws.cell(r,3,v)
        ws.cell(r,12,d); ws.cell(r,13,n)
    elif ws.cell(r,12).value in("İki katalog tutarlı","Tek katalog"):
        ws.cell(r,12,ws.cell(r,12).value+"; basılı katalogla aynı")
    st=ws.cell(r,12).value
    for c in range(1,14):
        cell=ws.cell(r,c); cell.alignment=Alignment(wrap_text=True,vertical="top")
        cell.fill=PatternFill("solid",fgColor=fill[st]) if st in fill else PatternFill(fill_type=None)
ws.auto_filter.ref=ws.dimensions
s=wb['Özet']; s.delete_rows(1,s.max_row)
s.append(["Vâkıf","Cilt sayısı"])
cnt=collections.Counter(ws.cell(r,3).value for r in range(2,ws.max_row+1))
for k,n in cnt.most_common(): s.append([k,n])
s.append(["Toplam",sum(cnt.values())])
for c in s[1]: c.font=Font(bold=True)
s[f"A{s.max_row}"].font=Font(bold=True); s[f"B{s.max_row}"].font=Font(bold=True)
s.append([]); s.append(["Karşılaştırma: Fatih Külliyesi Kitap Koleksiyonu (YEK, Aralık 2026), “Nüshalar” listesi."])
wb.save(P)
print(cnt.most_common()); print(collections.Counter(ws.cell(r,12).value for r in range(2,ws.max_row+1)))
