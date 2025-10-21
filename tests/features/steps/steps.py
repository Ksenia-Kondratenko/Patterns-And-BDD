from behave import given, when, then
import requests

from pages.notes_api import NotesAPI
from factories.note_factory import generate_note_payload

@given('there is a valid note with title "{title}" and content "{content}"')
def create_valid_note(context, title, content):
    context.note = {'title': title, 'content': content}

@when('sending a request to create the note')
def create_note(context):
    api = NotesAPI()
    context.response = api.create_note(context.note)

@then('the server response should have status code {status_code:d}')
def check_status_code(context, status_code):
    assert context.response.status_code == status_code, f"Expected status code: {status_code}, received: {context.response.status_code}"

@then('the response body should contain the created title')
def check_note_title(context):
    assert context.response.json()['title'] == context.note['title'], "Title in response does not match expectation"