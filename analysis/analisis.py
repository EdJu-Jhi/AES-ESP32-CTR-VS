import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

# =========================
# CARGAR DATOS
# =========================
ruta = "../data/AES.csv"
df = pd.read_csv(ruta)

# =========================
# PREPARACIÓN
# =========================
df["tipo"] = df["algoritmo"].apply(lambda x: "AES-128" if "128" in x else "AES-256")
df["tamano"] = df["algoritmo"].apply(lambda x: x.split("-")[1])

# =========================
# ANOVA CIFRADO
# =========================
g1 = df[df["algoritmo"]=="AES128-16"]["cifrado_us"]
g2 = df[df["algoritmo"]=="AES128-32"]["cifrado_us"]
g3 = df[df["algoritmo"]=="AES256-16"]["cifrado_us"]
g4 = df[df["algoritmo"]=="AES256-32"]["cifrado_us"]

f_val, p_val = stats.f_oneway(g1, g2, g3, g4)

print("ANOVA CIFRADO")
print("F =", f_val)
print("p =", p_val)

# =========================
# GRAFICO CIFRADO
# =========================
plt.figure()
df.boxplot(column="cifrado_us", by="algoritmo")
plt.title(f"Cifrado AES (p={p_val:.5f})")
plt.suptitle("")
plt.xlabel("Algoritmo")
plt.ylabel("Tiempo (us)")
plt.savefig("../results/cifrado_boxplot.png")
plt.close()

# =========================
# ANOVA DESCIFRADO
# =========================
g1 = df[df["algoritmo"]=="AES128-16"]["descifrado_us"]
g2 = df[df["algoritmo"]=="AES128-32"]["descifrado_us"]
g3 = df[df["algoritmo"]=="AES256-16"]["descifrado_us"]
g4 = df[df["algoritmo"]=="AES256-32"]["descifrado_us"]

f_val2, p_val2 = stats.f_oneway(g1, g2, g3, g4)

print("\nANOVA DESCIFRADO")
print("F =", f_val2)
print("p =", p_val2)

# =========================
# GRAFICO DESCIFRADO
# =========================
plt.figure()
df.boxplot(column="descifrado_us", by="algoritmo")
plt.title(f"Descifrado AES (p={p_val2:.5f})")
plt.suptitle("")
plt.xlabel("Algoritmo")
plt.ylabel("Tiempo (us)")
plt.savefig("../results/descifrado_boxplot.png")
plt.close()

# =========================
# THROUGHPUT
# =========================
throughput = df.groupby("algoritmo")[["throughput_cifrado","throughput_descifrado"]].mean()

throughput.plot(kind="bar")
plt.title("Throughput promedio")
plt.ylabel("Bytes/s")
plt.xticks(rotation=45)
plt.savefig("../results/throughput.png")
plt.close()

print("\nGráficos generados en /results/")
