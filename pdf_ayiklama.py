import pdfplumber

with pdfplumber.open(r"C:\Users\ASUS\Desktop\TOHUM VERİLERİ\2021 patates katalog.pdf") as pdf:

    page=pdf.pages[0]
    alan = (0, 0, page.width, 150)
    kirpilmis_sayfa = page.crop(alan)
    isim = kirpilmis_sayfa.extract_text()
    if isim:
        anahtar_isimi = isim.strip()
        print(f"Bulunan Key: {anahtar_isimi}")