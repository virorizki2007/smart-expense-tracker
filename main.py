import datetime
import json
import os

FILE_DATA = "data_harian.json"


def muat_data():
  if os.path.exists(FILE_DATA):
    with open(FILE_DATA, "r") as file:
      return json.load(file)
  return {"pengeluaran": [], "tugas": []}


def simpan_data(data):
  with open(FILE_DATA, "w") as file:
    json.dump(data, file, indent=4)


def tambah_pengeluaran(data):
  print("\n--- Tambah Pengeluaran ---")
  keterangan = input("Keterangan (misal: Makan Siang): ")
  try:
    jumlah = int(input("Nominal (Rp): "))
  except ValueError:
    print("Input nominal harus berupa angka!")
    return
  kategori = input("Kategori (Makan/Transport/Lainnya): ")
  tanggal = datetime.date.today().strftime("%Y-%m-%d")

  data["pengeluaran"].append({
      "tanggal": tanggal,
      "keterangan": keterangan,
      "jumlah": jumlah,
      "kategori": kategori,
  })
  simpan_data(data)
  print("Pengeluaran berhasil dicatat!")


def lihat_pengeluaran(data):
  print("\n--- Daftar Pengeluaran ---")
  if not data["pengeluaran"]:
    print("Belum ada catatan pengeluaran.")
    return

  total = 0
  for i, item in enumerate(data["pengeluaran"], 1):
    print(
        f"{i}. [{item['tanggal']}] {item['keterangan']} ({item['kategori']}) -"
        f" Rp{item['jumlah']:,}"
    )
    total += item["jumlah"]
  print(f"\nTotal Pengeluaran: Rp{total:,}")


def menu_tugas(data):
  while True:
    print("\n--- Manajemen Tugas ---")
    if not data["tugas"]:
      print("Belum ada tugas.")
    else:
      for i, t in enumerate(data["tugas"], 1):
        status = "Selesai" if t["selesai"] else "Belum"
        print(f"{i}. [{status}] {t['judul']}")

    print("\n1. Tambah Tugas | 2. Tandai Selesai | 3. Kembali")
    pilih = input("Pilih aksi: ")
    if pilih == "1":
      judul = input("Nama tugas: ")
      data["tugas"].append({"judul": judul, "selesai": False})
      simpan_data(data)
    elif pilih == "2":
      try:
        idx = int(input("Nomor tugas yang selesai: ")) - 1
        data["tugas"][idx]["selesai"] = True
        simpan_data(data)
      except (ValueError, IndexError):
        print("Nomor tugas tidak valid!")
    elif pilih == "3":
      break


def main():
  data = muat_data()
  while True:
    print("\n====================================")
    print("  SMART EXPENSE & TASK TRACKER")
    print("====================================")
    print("1. Tambah Pengeluaran")
    print("2. Lihat Laporan Pengeluaran")
    print("3. Kelola Daftar Tugas")
    print("4. Keluar")

    pilihan = input("Pilih menu (1-4): ")
    if pilihan == "1":
      tambah_pengeluaran(data)
    elif pilihan == "2":
      lihat_pengeluaran(data)
    elif pilihan == "3":
      menu_tugas(data)
    elif pilihan == "4":
      print("Terima kasih telah menggunakan aplikasi ini!")
      break
    else:
      print("Pilihan tidak valid.")


if __name__ == "__main__":
  main()
