import pandas as pd
import random

random.seed(42)

data = []

for _ in range(160):
    jam_tidur = round(random.uniform(4, 10), 1)

    if jam_tidur < 5:
        kualitas = random.choice(["Sangat buruk", "Buruk"])
    elif jam_tidur < 7:
        kualitas = random.choice(["Buruk", "Cukup"])
    elif jam_tidur < 8:
        kualitas = random.choice(["Cukup", "Baik"])
    else:
        kualitas = random.choice(["Baik", "Sangat baik"])

    data.append({
        "usia": random.randint(17, 25),
        "gender": random.choice(["Laki-Laki", "Perempuan"]),
        "jam_smartphone": round(random.uniform(3, 12), 1),
        "menit_sebelum_tidur": random.randint(0, 180),
        "hari_sebelum_tidur": random.randint(1, 7),
        "jam_tidur": jam_tidur,
        "kualitas_tidur": kualitas,
        "mengantuk": random.choice([
            "Tidak pernah", "Jarang", "Kadang-kadang", "Sering", "Selalu"
        ]),
        "gangguan_tidur": random.choice([
            "Sangat tidak setuju", "Tidak setuju", "Netral",
            "Setuju", "Sangat setuju"
        ])
    })

df = pd.DataFrame(data)
df.to_csv("data_dummy.csv", index=False)
print(f"{len(df)} data dummy berhasil dibuat: data_dummy.csv")
