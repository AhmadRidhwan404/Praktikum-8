try: 
    x = int(input("masukkan angka: "))
except ValueError:
    print("itu bukan angka!")
else:
    print(f"terimakasih, anda memasukkan angka {x}")
#logika lanjutan yang aman di jalankan jika input benar 
finally:
    print("sesi input selesai (blok finally selalu di eksekusi).")
    
