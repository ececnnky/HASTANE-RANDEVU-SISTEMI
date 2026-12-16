
randevular = []

while True:
    print("\n--- HASTANE RANDEVU SİSTEMİ ---")
    print("1. Randevu Oluştur")
    print("2. Randevuları Listele")
    print("3. Randevu İptal Et")
    print("4. Çıkış")

    secim = input("Seçiminiz: ")

    if secim == "1":
        hasta = input("Hasta adı: ")
        doktor = input("Doktor adı: ")
        tarih = input("Randevu tarihi: ")

        randevu = {
            "hasta": hasta,
            "doktor": doktor,
            "tarih": tarih
        }

        randevular.append(randevu)
        print("Randevu başarıyla oluşturuldu.")

    elif secim == "2":
        if len(randevular) == 0:
            print("Henüz randevu bulunmuyor.")
        else:
            for i, randevu in enumerate(randevular, 1):
                print(i, randevu)

    elif secim == "3":
        for i, randevu in enumerate(randevular, 1):
            print(i, randevu)

        numara = int(input("İptal edilecek randevu numarası: "))

        if 1 <= numara <= len(randevular):
            randevular.pop(numara - 1)
            print("Randevu iptal edildi.")
        else:
            print("Geçersiz randevu numarası.")

    elif secim == "4":
        print("Program sonlandırıldı.")
        break

    else:
        print("Geçersiz seçim!")
