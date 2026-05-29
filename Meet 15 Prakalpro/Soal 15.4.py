def hitung_total_angka(bilangan):
    if bilangan < 10:
        return bilangan
    else:
        angka_terakhir = bilangan % 10
        sisa_bilangan = bilangan // 10
        return angka_terakhir + hitung_total_angka(sisa_bilangan)
    
print(hitung_total_angka(234))
print(hitung_total_angka(12345))
print(hitung_total_angka(9))



