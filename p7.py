def InputAngka(pesan):
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            print("Harus Angka")

def fibonacci(N):
    if N<= 1:
        return N
    else:
        return fibonacci(N-2)+fibonacci(N-1)
    
def perkalian(M,N):
    return M*N

while True:
    print("\n- Menu Pilihan -")
    print("1. Barisan fibonacci")
    print("2. Perkalian")
    print("keluar (0)")

    pilihan = InputAngka("\nPilih Menu : ")

    if pilihan == 0:
        print("Terima Kasih")
        break

    elif pilihan == 1:
        N = int(input('Masukkan Jumlah Suku : '))
    
        for i in range(1,N+1):
            print(fibonacci(i), end=(' '))
        print()

    elif pilihan == 2:
        M = int(input('Masukkan Suatu Bilangan Bulat    : '))
        N = int(input('Masukkan Suatu Bilangan Pengali  : '))

        hasil = perkalian(M,N)

        print("Hasil Perkalian : ", hasil)

    else:
        print("pilih menu")