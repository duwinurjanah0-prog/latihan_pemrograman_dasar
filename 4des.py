saldo = 8000000

def tarik_tunai(pin, nominal):
    result = "gagal"
    global saldo
    if pin ==412261:
        saldo-=nominal
        print("anda berhasil tarik uang {}", format(nominal))
        print("sisa saldo {}", format(saldo))
        result = "sukses"
    else:
        print("pin anda salah")

    return result

def transfer_uang(pin,norek,nominal):
      result = "gagal"
      global saldo
      if pin == 412261 and norek == 12070177:
            saldo-=nominal
            print("anda berhasil transfer {} ke {}".format(nominal,norek))
            print("sisa saldo {}".format(saldo))
            result = "sukses"
      else:
        print("pin anda salah")
        result= "gagal"

      return result

proses_transfer = transfer_uang(412261,  12070177, 1000000)
print(proses_transfer)

proses_tarik = tarik_tunai(412261, 3000000)
print(proses_tarik)
