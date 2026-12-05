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

