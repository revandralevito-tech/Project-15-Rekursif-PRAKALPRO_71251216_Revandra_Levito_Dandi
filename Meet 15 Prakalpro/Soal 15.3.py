def hitung_total_bilangan_ganjil(batas_akhir):
    if batas_akhir == 1:
        return 1
    elif batas_akhir % 2 != 0:
        return batas_akhir + hitung_total_bilangan_ganjil(batas_akhir - 2)
    else:
        return hitung_total_bilangan_ganjil (batas_akhir - 1)

angka_terakhir = 9 
print(hitung_total_bilangan_ganjil(angka_terakhir))

