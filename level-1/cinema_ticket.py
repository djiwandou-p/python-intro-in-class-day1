movie_title = "Avengers: Revo Edition"
seat_type = "VIP"
base_price = 100_000

if seat_type == "VIP":
    final_price = base_price * 1.5
else:
    final_price = base_price

print(f"Film: {movie_title}")
print(f"Jenis kursi: {seat_type}")
print(f"Harga tiket: Rp {final_price:,}")