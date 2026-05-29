def cek_palindrom(teks):

    def bersihkan(t):
        t = t.lower()
        hasil_bersih = ''.join([huruf for huruf in t if huruf.isalnum()])
        return hasil_bersih
    
    teks_bersih = bersihkan(teks)

    def pemeriksa(s):
        if len(s) < 2:
            return True 
        if s[0] != s [-1]:
            return False
        return pemeriksa(s[1:-1])

    return pemeriksa(teks_bersih)

print(cek_palindrom("Kasur ini rusak"))
print(cek_palindrom("Malam"))
print(cek_palindrom("pemrograman"))
