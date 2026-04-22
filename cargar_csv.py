import pandas as pd
from pymongo import MongoClient
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

def main():
    try:
        # Conexión a MongoDB Atlas
        uri = os.getenv("MONGO_URI")
        client = MongoClient(uri)

        db = client[os.getenv("DB_NAME")]
        collection = db[os.getenv("COLLECTION_NAME")]

        print("🔌 Conectado a MongoDB Atlas")

        # LIMPIEZA DE COLECCIÓN (EVITA DUPLICADOS)
        collection.delete_many({})
        print("🧹 Colección limpiada")

        # Leer CSV
        df = pd.read_csv("data/telemetria_racks.csv")

        # Convertir a lista de diccionarios
        data = df.to_dict(orient="records")

        # Insertar en MongoDB
        if data:
            collection.insert_many(data)
            print(f"✅ {len(data)} registros insertados correctamente")
        else:
            print("❌ No hay datos para insertar")

    except Exception as e:
        print("❌ Error:", e)


if __name__ == "__main__":
    main()