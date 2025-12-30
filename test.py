#liste veri tipi örneği
ogrenci_liste = ["Ali", "Ayşe", "Mehmet", "Fatma", "Fırat"]
ogrenci_liste.append("Can") #listeye eleman ekleme
ogrenci_liste.remove("Ayşe") #listeden eleman çıkarma
print(ogrenci_liste)

# tuple (demet) veri yapısı (tanımlandıkta sonra değiştirilemez!)
renkler = ("kırmızı", "mavi", "yeşil")
print(renkler[2])   

# liste ve tuple içinde eleman arama
print("mor" in renkler)
print("Fırat" in ogrenci_liste)

#liste ve tuple uzunluğu
print(len(ogrenci_liste))    
print(len(renkler)) 

# liste ve tuple veri yapılarında bir elemanın adedini bulma

sayilar = [1, 2, 3, 2, 4, 2, 5]
adet = sayilar.count(2)

markalar = ("Toyota", "Honda", "Ford", "Toyota")
adet_markalar = markalar.count("Toyota")
print(adet_markalar)

#dictionary (sözlük) veri yapısı (elemanların indexleri 0'dan başlamak zorunda değil)
ogrenci = {71: "eren",85:"enes",87:"fırat",89:"yusuf",93:"emirhan"}
print(ogrenci[87])

# indeksler sayı olmak zorunda değil
araba = {"bmw": "alman", "toyota": "japon", "ford": "amerikan", "ferrari": "italyan", "renault": "fransız", "togg": "türk"}
print(araba["ferrari"])

#sadece anahtarları (key) listeleme
print(araba.keys())

#sadece değerleri (value) listeleme
print(araba.values())

#liste, tuple ve dictionary veri yapılarında eleman ortak metotlar
#örnek: veri yapısının boş olup olmadığını kontrol etme
bos_liste = []
bos_tuple = ()
bos_dict = {}
print(len(bos_liste) == 0)
print(len(bos_tuple) == 0)  
print(len(bos_dict) == 0)   

#örnek: veri yapısını tamamen temizleme
sayilar_listesi = [1, 2, 3, 4, 5]
sayilar_listesi.clear()
print(sayilar_listesi)

renk_tuple = ("kırmızı", "mavi", "yeşil")
renk_tuple = ()  # tuple'lar değiştirilemez, bu şekilde boş bir tuple oluşturulur
print(renk_tuple)

araba_dict = {"bmw": "alman", "toyota": "japon"}
araba_dict.clear()
print(araba_dict)


