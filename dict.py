f = open("data_kontak.csv", "r")
data = f.readlines()
f.close()

dict_kontak = {}

for baris in data[1:]:
    no, nama, telp = baris.strip().split(",")
    dict_kontak[nama] = telp

print("DATA DICTIONARY:")
print(dict_kontak)
