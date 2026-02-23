import os
from supabase import create_client, Client

class DBService:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DBService, cls).__new__(cls)
            cls._instance.client = cls._init_client()
        return cls._instance

    @staticmethod
    def _init_client() -> Client:
        url = os.getenv("SUPABASE_URL")
        key = os.getenv("SUPABASE_KEY")
        
        if not url or not key:
            # Fallback for development if envs are missing to prevent crash on import
            print("Warning: SUPABASE_URL or SUPABASE_KEY not set. DB operations will fail.")
            return None
            
        return create_client(url, key)

    def get_client(self) -> Client:
        return self.client

    # --- Process Operations ---

    def create_process(self, description: str, diagram_data: dict) -> dict:
        """Creates a new process and returns the full record (including tokens)."""
        data = {
            "description": description,
            "diagram_data": diagram_data
        }
        response = self.client.table("processes").insert(data).execute()
        return response.data[0] if response.data else None

    def get_process_public(self, process_id: str) -> dict:
        """Fetches process data safe for public view (excludes admin_token)."""
        response = self.client.table("processes").select("id, description, diagram_data, created_at, updated_at").eq("id", process_id).execute()
        return response.data[0] if response.data else None

    def get_process_admin(self, process_id: str, admin_token: str) -> dict:
        """Fetches process only if admin_token matches."""
        response = self.client.table("processes").select("*").eq("id", process_id).eq("admin_token", admin_token).execute()
        return response.data[0] if response.data else None

    def update_process(self, process_id: str, description: str, diagram_data: dict) -> dict:
        data = {
            "description": description,
            "diagram_data": diagram_data
        }
        # If we had a trigger in DB, we wouldn't need to manually set updated_at here.
        # But we'll add the trigger to schema.sql later. For now, we let DB handle defaults if any.
        response = self.client.table("processes").update(data).eq("id", process_id).execute()
        return response.data[0] if response.data else None

    # --- Suggestion Operations ---

    def create_suggestion(self, process_id: str, suggested_text: str) -> dict:
        data = {
            "process_id": process_id,
            "suggested_text": suggested_text,
            "status": "pending"
        }
        response = self.client.table("suggestions").insert(data).execute()
        return response.data[0] if response.data else None

    def get_pending_suggestions(self, process_id: str) -> list:
        response = self.client.table("suggestions").select("*").eq("process_id", process_id).eq("status", "pending").execute()
        return response.data

    def get_suggestion(self, suggestion_id: str) -> dict:
        response = self.client.table("suggestions").select("*").eq("id", suggestion_id).execute()
        return response.data[0] if response.data else None

    def update_suggestion_status(self, suggestion_id: str, status: str) -> dict:
        data = {"status": status}
        response = self.client.table("suggestions").update(data).eq("id", suggestion_id).execute()
        return response.data[0] if response.data else None
