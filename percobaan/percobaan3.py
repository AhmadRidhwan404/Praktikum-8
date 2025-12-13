try:
    val = int(input("masukkan sebuahh bilangan bulat possitif"))
    print("anda memasukkan:", val)
    hasil = 10 / val 
    print("10 dibagi angka tersebut adaalah:", hasil)
except ValueError:
    print("input salah! pastikan anda memasukkan angka bukan huruf.")
except ZeroDivisionError:
    print("input salah! angka tidak boleh nol.")
except Exception as e:
    print(f"terjadi error yang tidak di ketahui: {e}")
    
