def hitung_kombinasi(total, dipilih):
    if dipilih == 0 or dipilih == total:
        return 1
    else:
        return hitung_kombinasi(total-1, dipilih-1) + hitung_kombinasi(total-1, dipilih)
    
print(hitung_kombinasi(5, 2))
print(hitung_kombinasi(4, 2))
print(hitung_kombinasi(7,3))
