Feature: Working with Notes

# Создание заметок
# Тест 1 Успешное создание заметки с валидными данными
Scenario: Successfully creating a note
  Given there is a valid note with title "Test" and content "This is a note"
  When sending a request to create the note
  Then the server response should have status code 201
  And the response body should contain the created title