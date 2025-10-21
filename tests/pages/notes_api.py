import requests

class NotesAPI:
    BASE_URL = 'http://127.0.0.1:8000/api/notes/'

    def create_note(self, note_data):
        return requests.post(self.BASE_URL, json=note_data)