#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gece Yarısı Buzdolabı Muhabbeti
Dünyanın en gereksiz, en absürt, en aç karnına çalışan programı.
"""

import random
import time

def buzdolabi_soyle():
    sozler = [
        "Bak, o yoğurdu yeme. O yoğurt 2019'dan beri orada. O artık yoğurt değil, anı.",
        "Işığı açtın ya, şimdi herkes uyandı. Zeytinler bile.",
        "Sana bir sır vereyim mi? O sütün son kullanma tarihi geçmiş değil, o süt zaman yolculuğu yaptı.",
        "Neden her gece buraya geliyorsun? Ben sadece soğuk bir kutuydum, sen beni varoluşçu yaptın.",
        "Yumurta mı istiyorsun? Yumurtalar şu an grup terapisi yapıyor, rahatsız etme.",
        "Kapa kapa, dışarı çok sıcak. Yani senin için değil, benim için."
    ]
    return random.choice(sozler)

def sen_soyle():
    sozler = [
        "Sadece bir dilim peynir...",
        "Sen beni anlıyorsun değil mi?",
        "Neden hep dolusun ama hiçbir şey yok?",
        "Bir kola var mı? Yoksa o da felsefe mi yapıyor?",
        "Tamam tamam, kapatıyorum. Ama yarın yine gelirim."
    ]
    return random.choice(sozler)

def muhabbet_baslat():
    print("\n" + "="*50)
    print("GECE YARISI BUZDOLABI MUHABBETİ BAŞLADI")
    print("Saat: 03:00 (her zaman)")
    print("="*50 + "\n")
    
    for i in range(5):
        print(f"Sen: {sen_soyle()}")
        time.sleep(1.5)
        print(f"Buzdolabı: {buzdolabi_soyle()}")
        time.sleep(2)
        print()
    
    print("Muhabbet bitti. Buzdolabı kapısı kapandı. Işık söndü.")
    print("Ama sen hâlâ oradasın. Çünkü açsın.")

if __name__ == "__main__":
    muhabbet_baslat()
    # Gizli not: bazen en büyük muhalefet, sessiz kalan buzdolabıdır. 
    # (saklandı, kimse görmesin diye buraya yazdım)
