import pandas as pd

# Afficher toutes les colonnes (sinon Pandas en cache une partie avec "...")
pd.set_option("display.max_columns", None)

# Charger le fichier. low_memory=False évite un avertissement
# sur les gros fichiers aux colonnes de types mélangés
df = pd.read_csv("data/74.csv.gz", low_memory=False)

# Les réflexes de la leçon 2
print(df.shape)
print(df.columns)
print(df.head())


print(df["type_local"].value_counts())

print(df[["valeur_fonciere", "surface_reelle_bati", "nombre_pieces_principales"]].describe())

logements = df[df["type_local"].isin(["Maison", "Appartement"])]
print(logements)
print(len(logements))

logement_clean = logements[logements["valeur_fonciere"] > 10000]
print(logement_clean)

print(logement_clean[["valeur_fonciere", "surface_reelle_bati", "nombre_pieces_principales"]].describe())

logement_final = logement_clean[(logement_clean["surface_reelle_bati"] >= 9) & (logement_clean["nombre_pieces_principales"] >= 1)]
print(len(logement_final))

#print(len(logement_clean) - len(logement_final))
print(f"Rows removed: {len(logement_clean) - len(logement_final)}")

print(logement_final[["valeur_fonciere", "surface_reelle_bati", "nombre_pieces_principales"]].describe())

logement_final["prix_m2"] = (logement_final["valeur_fonciere"] / logement_final["surface_reelle_bati"])
print(logement_final)

prix_moyen = logement_final.groupby("nom_commune")["prix_m2"].agg(["mean", "median", "count"])
print(prix_moyen)

print(prix_moyen.sort_values("mean", ascending=False).head(10).round(2))

print(logement_final.groupby("type_local")["prix_m2"].mean().round(2))

communes_fiables = prix_moyen[prix_moyen["count"] >= 30]
print(communes_fiables)

print(communes_fiables.sort_values("median", ascending=False).head(10).round(2))


print(logement_final.isna().sum().sort_values(ascending=False))

nb_logements_par_vente = logements["id_mutation"].value_counts()

# The sales with exactly one housing unit
ventes_simples = nb_logements_par_vente[nb_logements_par_vente == 1].index

# Keep only those sales
logement_final = logement_final[logement_final["id_mutation"].isin(ventes_simples)]
print(f"Rows after removing grouped sales: {len(logement_final)}")

# Above 20,000 €/m2: a mix of data entry errors and real luxury properties
# They cannot be checked one by one and represent only ~0.4% of the data
# so they are removed. Limitation: the model will be less reliable for ultra-luxury
logement_final = logement_final[logement_final["prix_m2"] <= 20000]
print(len(logement_final))

logement_model = logement_final[["valeur_fonciere", "surface_reelle_bati", "nombre_pieces_principales", "type_local", "nom_commune", "surface_terrain", "prix_m2"]]

print(logement_model.shape)

logement_model["surface_terrain"] = logement_model["surface_terrain"].fillna(0)
print(logement_model)

print(logement_model.isna().sum().sort_values(ascending=False))

print(logement_model["surface_terrain"].describe())

import sqlite3

import pandas as pd

# Open connection to SQL
conn = sqlite3.connect("data/dvf.db")

logement_model.to_sql('logements', conn, index=False, if_exists="replace")

top10 = """
        SELECT nom_commune, ROUND(AVG(prix_m2), 2) as prix_moyen, COUNT(*) as nb_ventes
        FROM logements 
        GROUP BY  nom_commune
        HAVING COUNT(*) >= 30
        ORDER BY prix_moyen DESC
        LIMIT 10
"""

print(pd.read_sql(top10, conn))

conn.close()

