'''
Buatlah variabel dictionary dengan nama "data_diri",
variabel tersebut berisi identitas diri Anda berdasarkan ketentuan berikut.
- Memiliki key bernama "firstName":
    - Isi value dengan nama depan Anda, pastikan bertipe data string.
- Memiliki key bernama "lastName":
    - Isi value dengan nama terakhir Anda, pastikan bertipe data string.
- Memiliki key bernama "age":
    - Isi value dengan umur Anda, pastikan bertipe data integer.
- Memiliki key bernama "isMarried":
    - Isi value dengan status pernikahan Anda, pastikan bertipe data boolean.

Catatan:
- Value pada dictionary harus berupa nilai sesungguhnya (literal) seperti string, 
  bilangan bulat (integer), dan boolean (benar atau salah).
'''
data_diri = {
    "firstName": "Gita",
    "lastName": "Wulandari",
    "age": 21,
    "isMarried": False
}
print("First Name", data_diri["firstName"])
print("Last Name", data_diri["lastName"])
print("Age", data_diri["age"])
print("Is Married", data_diri["isMarried"])

# Atau bisa juga dengan cara berikut
data_diri = { "firstName": "Gita", "lastName": "Wulandari", "age": 21, "isMarried": False }
print(data_diri)