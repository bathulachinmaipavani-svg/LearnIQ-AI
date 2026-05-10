import os
from google.cloud import firestore

class FirestoreDB:
    def __init__(self):
        # In production, use service account credentials
        self.db = firestore.Client()

    async def save_message(self, user_id: str, message: Dict[str, Any]):
        doc_ref = self.db.collection("users").document(user_id).collection("chats").document()
        doc_ref.set(message)

    async def get_history(self, user_id: str, limit: int = 10):
        messages = self.db.collection("users").document(user_id).collection("chats").order_by("timestamp").limit(limit).stream()
        return [m.to_dict() for m in messages]

    async def save_task(self, user_id: str, task: Dict[str, Any]):
        self.db.collection("users").document(user_id).collection("tasks").add(task)
