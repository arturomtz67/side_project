
import pandas as pd
import requests


url = "https://es.wikipedia.org/wiki/Anexo:Estad%C3%ADsticas_del_Cruz_Azul_F%C3%BAtbol_Club"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)
response.raise_for_status()  # falla si hay error HTTP

tables = pd.read_html(response.text, header=0)

print("Tablas encontradas:", len(tables))
tables[0].head()

for i, t in enumerate(tables):
    print(i, list(t.columns))


# choose the 3 tables: 1 liga mx, 3 concacaf and 4 libertadores
all_tables = [tables[1], tables[3], tables[4]]

# Check that are the correct tables
for i, df in zip([1, 3, 4], all_tables):
    print(f"\nTable {i}")
    print(df.head())


# Creat function to standarized the 3 tables and create a df
def standardize(df, torneo_name, ed_col, ronda_col):
    df = df.copy()
    df.columns = df.columns.astype(str).str.strip()

    df = df.rename(columns={
        ed_col: "edicion",
        ronda_col: "ronda",
    })

    df["torneo"] = torneo_name
    df["año"] = df["edicion"].astype(str).str.extract(r"(\d{4})").astype("Int64")

    return df[["torneo", "edicion", "año", "ronda"]]

# Liga MX (index 1)
liga_mx = standardize(
    tables[1],
    torneo_name="liga_mx",
    ed_col="Torneo",
    ronda_col="Ronda"
)

# Concacaf (index 3)
concacaf = standardize(
    tables[3],
    torneo_name="concacaf",
    ed_col="Edición",
    ronda_col="Resultado"
)

# Libertadores (index 4)
libertadores = standardize(
    tables[4],
    torneo_name="libertadores",
    ed_col="Edición",
    ronda_col="Resultado"
)

# Merge the 3 into one dataset 
df_merged = pd.concat([liga_mx, concacaf, libertadores], ignore_index=True)

df_ca = df_merged[df_merged["año"] >= 1998].copy()

print(df_ca.head())
print(df_ca.info())


# Clean columns values 
df_ca = df_ca.apply(
    lambda col: (
        col.astype(str)
           .str.lower()
           .str.replace(r"\s+", "_", regex=True)
        if col.dtype == "object"
        else col
    )
)

print(df_ca.head())
print(df_ca.info())


# Delete the torneos were cruz azul did not qualify to liguilla and clausura 2020 tournament as it was cancelled due to covid
import numpy as np
df_ca["ronda"] = df_ca["ronda"].replace("nan", np.nan)

df_ca = df_ca[
    (df_ca["ronda"].notna()) &
    (df_ca["ronda"] != "no_clasificó")
].copy()


# Export as an Excel file to add manually the other relevant data
df_ca.to_excel("Input/df_ca_clean.xlsx", index=False)


# Sources
# https://es.wikipedia.org/wiki/Anexo:Estad%C3%ADsticas_del_Cruz_Azul_F%C3%BAtbol_Club

# https://es.wikipedia.org/wiki/Torneo_Verano_1998_(M%C3%A9xico)

# https://www.transfermarkt.mx/liguilla-clausura/startseite/wettbewerb/POME/saison_id/1997
