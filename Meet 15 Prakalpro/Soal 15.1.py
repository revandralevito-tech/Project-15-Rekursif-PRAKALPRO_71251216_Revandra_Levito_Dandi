def cek_prima(angka, pembanding=None):
    if pembanding is None:
        pembanding = angka - 1
    
    if angka < 2:
        return False
    elif pembanding == 1:
        return True
    elif angka % pembanding == 0:
        return False
    else:
        return cek_prima(angka, pembanding - 1)

nilai = int(input("Masukkan sebuah bilangan: "))

if cek_prima(nilai):
    print(f"{nilai} merupakan bilangan prima")
else:
    print(f"{nilai} bukan bilangan prima")

    