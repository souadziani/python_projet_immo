import sqlite3

import matplotlib.pyplot as plt

import pandas as pd 

conn = sqlite3.connect("data/dvf.db")
logements = pd.read_sql("SELECT * FROM logements", conn)
conn.close()

prix_median = logements.groupby("nom_commune")["prix_m2"].agg(["median", "count"]).round(2)

communes_fiables = prix_median[prix_median["count"] >= 30]

top10 = communes_fiables.sort_values("median", ascending=False).head(10)
print(top10)

top10 = top10.sort_values("median", ascending=True)

plt.figure(figsize=(8,5))

plt.barh(top10.index, top10["median"])

plt.title("Top 10 municipalities by median price per m2")
plt.xlabel("Median price per m2 (€)")
plt.ylabel("Municipality")

plt.tight_layout()
plt.savefig("figures/top10_communes.png")

plt.show()

# Build Histogram 

plt.figure(figsize=(8,5))

plt.hist(logements["prix_m2"], bins=50, edgecolor="white")

plt.title("Distribution of price per m2 - Haute Savoie 2025")
plt.xlabel("Price per m2 (€)")
plt.ylabel("Number of Sales")

plt.tight_layout()
plt.savefig("figures/distribution_prix_m2.png")

plt.show()

prix_outliers = logements[logements["prix_m2"] > 20000]
print(len(prix_outliers))

print(prix_outliers [["nom_commune", "type_local", "surface_reelle_bati", "valeur_fonciere", "prix_m2"]].sort_values("prix_m2", ascending=False).head(15))

