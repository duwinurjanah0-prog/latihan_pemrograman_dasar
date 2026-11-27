penumpang = ["William", "Kate", "Anderson", "Jame", "Mady"]
print("a. List penumpang:", penumpang)
penumpang.append("Jones")
print("b. Setelah ditambahkan Jones:", penumpang)
penumpang[2] = "Grace"
print("c. Setelah Anderson diganti Grace:", penumpang)
print("d. Apakah ada Thomson?", "Thomson" in penumpang)
penumpang.sort()
print("e. List setelah diurutkan:", penumpang)
print("f. Daftar 6 penumpang")
for nama in penumpang:
    print(nama)
penumpang.clear()
print("g. List setelah dikosongkan:", penumpang)
