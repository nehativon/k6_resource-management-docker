import time

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


print("=== Pengujian Resource Management Docker ===")

start_time = time.time()

jumlah_prima = 0

for angka in range(2, 200000):
    if is_prime(angka):
        jumlah_prima += 1

end_time = time.time()

execution_time = end_time - start_time

print(f"Jumlah bilangan prima : {jumlah_prima}")
print(f"Waktu eksekusi : {execution_time:.2f} detik")
