#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SONSUZ RANDEVU BEKLEME MAKİNESİ v0.0.1-alpha-omega
Bu kod gerçekten çalışır. Randevunuzu alır, sonra sonsuza dek erteler.
Çay içmeden çalışmaz. Çay bitince de çalışmaz. Her şey yolunda.
"""

import time
import random
from datetime import datetime, timedelta

class SonsuzRandevuMakinesi:
    def __init__(self):
        self.bahane_havuzu = [
            "Memur çay molasında, 47 dakika sonra döner (ama dönmez).",
            "Sistem güncelleniyor. Güncelleme 2014'ten beri sürüyor.",
            "Evraklar kayboldu. Yeni evraklar da kaybolacak.",
            "Yetkili kişi şu an 'birazdan' diyor. Birazdan 3 yıldır sürüyor.",
            "Randevu sisteminin randevu sistemi çöktü. Tekrar deneyin (yarın).",
            "Kedi klavyeye bastı, tüm randevular şifrelendi.",
            "Hava çok sıcak, memurlar eridi. Soğumaları bekleniyor.",
            "Bakanlık yeni bir form icat etti. Formu doldurmak için önce randevu almanız lazım.",
            "Yıldızlar hizalanmadı. Randevunuz astrolojik olarak uygun değil.",
            "Bilgisayar 'bir dakika' diyor. Bir dakika 14 saat sürdü.",
            "Yeni eklenen bahane: Sistemin kendisi de randevu bekliyor, çünkü kendi randevusunu da erteledi."
        ]
        # Gizli not: bazen sistemin kendisi de randevu bekliyor, çünkü her şey bir üstüne bağlıdır ve üst de altına.
        self.gizli_mesaj = "V1J1bG1hbGlrIGljaW4gYnVyb2tyYXNpIGJpbGVyZWsgYmlyIG5lZGVuIGRlZ2lsIGFua2FrIGJpciBzaXN0ZW1kaXIu"  # base64: something about bureaucracy

    def randevu_al(self, isim, istenen_tarih):
        print(f"\n=== RANDEVU ALINDI ===")
        print(f"Sayın {isim}, {istenen_tarih} için randevunuz kaydedildi.")
        print("Şimdi bekleme süreci başlıyor... (hiç bitmeyecek)")
        
        mevcut_tarih = datetime.strptime(istenen_tarih, "%Y-%m-%d") if isinstance(istenen_tarih, str) else istenen_tarih
        erteleme_sayisi = 0
        
        try:
            while True:
                erteleme_sayisi += 1
                bahane = random.choice(self.bahane_havuzu)
                ek_gun = random.randint(1, 45)
                mevcut_tarih += timedelta(days=ek_gun)
                print(f"\n[Erteleme #{erteleme_sayisi}]")
                print(f"Yeni tarih: {mevcut_tarih.strftime('%Y-%m-%d')}")
                print(f"Bahane: {bahane}")
                print("Lütfen sabırlı olun. Sabır da randevu bekliyor.")
                time.sleep(2)  # Gerçekçi bekleme hissi için
                if erteleme_sayisi > 1000:
                    print("\n!!! UYARI: Evrenin ısı ölümü yaklaşıyor ama randevunuz hâlâ yok. !!!")
        except KeyboardInterrupt:
            print(f"\n\nRandevu süreci {erteleme_sayisi} kez ertelendi ve siz vazgeçtiniz.")
            print("Bu normaldir. Kimse gerçekten randevusuna gitmez zaten.")
            print("Teşekkürler, Sonsuz Randevu Bekleme Makinesi'ni kullandığınız için.")

if __name__ == "__main__":
    makine = SonsuzRandevuMakinesi()
    print("SONSUZ RANDEVU BEKLEME MAKİNESİ'ne hoş geldiniz!")
    print("(Ctrl+C ile çıkabilirsiniz, ama randevunuz yine ertelenmiş olur)")
    isim = input("Adınız: ")
    tarih = input("İstediğiniz tarih (YYYY-MM-DD): ")
    makine.randevu_al(isim, tarih)
