import unittest
from unittest.mock import MagicMock, patch
from services.db_service import DBService

class TestDBService(unittest.TestCase):
    @patch('services.db_service.create_client')
    @patch('services.db_service.os.getenv')
    def setUp(self, mock_getenv, mock_create_client):
        mock_getenv.side_effect = lambda k: "test_val" if k in ["SUPABASE_URL", "SUPABASE_KEY"] else None
        self.mock_client = MagicMock()
        mock_create_client.return_value = self.mock_client
        
        # Reset singleton for testing
        DBService._instance = None
        self.db = DBService()

    def test_get_process_public_filters_columns(self):
        self.db.get_process_public("proc_id")
        self.mock_client.table.assert_called_with("processes")
        self.mock_client.table().select.assert_called_with("id, description, diagram_data, created_at, updated_at")

    def test_get_suggestion(self):
        mock_query = self.mock_client.table().select().eq()
        mock_query.execute.return_value.data = [{"id": "sug_id", "text": "test"}]
        
        res = self.db.get_suggestion("sug_id")
        
        self.mock_client.table.assert_called_with("suggestions")
        self.assertEqual(res["id"], "sug_id")

if __name__ == '__main__':
    unittest.main()
