def pembayaran(produk_beli,uang_pembayaran):
    produk = {"permen":500, "mie":3500, "milo":2000}

    bayar = 0
    for key, value in produk_beli.items():
        if key in produk:
            bayar += produk[key] * value
        print("Harus dibayar : {}".format(bayar))

    kembalian = uang_pembayaran - bayar
    return kembalian
if __name__ == "__main__":
    produk_beli = {"permen":2, "mie":5, "milo":2}
    uang_pembayaran = 50000
    print("uang pembayaran : {}".format(uang_pembayaran))
    pembayaran_pertama = pembayaran(produk_beli, uang_pembayaran)
    print("kembalian : {}".format(pembayaran_pertama))