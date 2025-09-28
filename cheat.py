import pymem
import time

# Input
game_name = input('Masukkan nama proses game (contoh : jawa.exe): ')

# Inisialisasi
pm = pymem.Pymem(game_name)
module_base = pymem.process.module_from_name(pm.process_handle, game_name).lpBaseOfDll

# Pointer chain jir ini pake cheat engine kalo mau nyari
base_offset = 0x052A8500
offsets = [0x100, 0x3D0, 0x28, 0x4F4]

# Traverse pointer chain
address = module_base + base_offset
print(f"\n Alamat awalnya ni bos: {hex(address)}")

for i, offset in enumerate(offsets):
    address = pm.read_ulonglong(address) + offset
    print(f"Level {i}: {hex(address)}")

# tulis nilai
current_value = pm.read_int(address)
print(f"Point Saat ini: {current_value}")

new_value = int(input('Masukkan nilai point baru: '))

pm.write_int(address, new_value)
print(f"Anjay dah nambah coy jadi: {new_value}")
time.sleep(6)
