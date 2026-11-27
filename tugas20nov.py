hari_pertama = {"keju", "tepung", "garam", "gula", "coklat"}
hari_kedua = {"garam", "gula", "coklat", "kecap"}

print("a. Pembelian hari pertama:", hari_pertama)
print("   Pembelian hari kedua:", hari_kedua)

hari_kedua.add("keju")
print("b. Setelah ditambahkan keju:", hari_kedua)

print("c. Barang yang sama:",hari_pertama.intersection(hari_kedua))

print("d. Barang hari pertama saja:",hari_pertama.difference(hari_kedua))

print("e. Setelah garam dihapus:", hari_pertama)

print("f. Barang hari kedua saja:", hari_kedua.difference(hari_pertama))

print("g. Barang yang tidak sama:", hari_pertama.symmetric_difference(hari_kedua))

print("h. Semua pembelian hari pertama:", hari_pertama)

print("i. Semua pembelian hari kedua:", hari_kedua)