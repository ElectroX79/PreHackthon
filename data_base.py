import os
from dotenv import load_dotenv
from supabase import create_client, Client
from postgrest.exceptions import APIError


class DatabaseManager:
    def __init__(self):
        self.supabase: Client | None = None

    def connect_database(self) -> bool:
        load_dotenv()

        url = os.getenv("SUPABASE_URL")
        key = os.getenv("SUPABASE_ANON_KEY")
        email = os.getenv("SUPABASE_USER_EMAIL")
        password = os.getenv("SUPABASE_USER_PASSWORD")

        try:
            self.supabase = create_client(url, key)
        except Exception as e:
            print(f"Database-client connection error: {e}")
            return False

        try:
            self.supabase.auth.sign_in_with_password({
                "email": email,
                "password": password
            })
        except Exception as e:
            print(f"User Auth error: {e}")
            return False

        print("Connected to database")
        return True

    def get_select_database(self, table_name: str) -> list[dict]:
        try:
            res = self.supabase.table(table_name).select("*").execute()
            return res.data
        except APIError as e:
            print(f"Error en SELECT ({table_name}): {e.message}")
            return []

    def insert_rows_database(self, table_name: str, rows: dict | list[dict]) -> list[dict]:
        try:
            res = self.supabase.table(table_name).insert(rows).execute()
            return res.data
        except APIError as e:
            print(f"Error en INSERT ({table_name}): {e.message}")
            return []

    def delete_row_by_id(self, table_name: str, row_id: str) -> bool:
        try:
            res = self.supabase.table(table_name).delete().eq("id", row_id).execute()

            if not res.data:
                print(f"No se encontró ningún registro en {table_name} con id: {row_id}")
                return False

            print("Registro eliminado:", res.data[0])
            return True

        except APIError as e:
            print(f"Error al eliminar ({table_name}): {e.message}")
            return False

    def update_row_by_id(self, table_name: str, row_id: str, datos_nuevos: dict) -> dict | None:
        try:
            res = (
                self.supabase.table(table_name)
                .update(datos_nuevos)
                .eq("id", row_id)
                .execute()
            )

            if not res.data:
                print(f"No se encontró ningún registro en {table_name} con id: {row_id}")
                return None

            return res.data[0]

        except APIError as e:
            print(f"Error al actualizar ({table_name}): {e.message}")
            return None