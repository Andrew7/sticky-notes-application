"""
I used Anthropic Claude (2026) (Accessed 09 June 2026) to generate these test cases
Using CRUD framework for testing

Use Case Test 1: Create a Note
Tests that a user can successfully create a new sticky note
by submitting a POST request with valid data.
"""

from django.test import TestCase, Client
from django.urls import reverse
from notes.models import Note


class CreateNoteTestCase(TestCase):
    """Tests for the Create Note use case."""

    def setUp(self):
        """Set up the test client before each test."""
        self.client = Client()
        self.create_url = reverse("note_create")

    def test_create_note_page_loads(self):
        """
        Test that the create note form page loads successfully
        with a GET request (HTTP 200).
        """
        response = self.client.get(self.create_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "notes/note_form.html")

    def test_create_note_with_valid_data(self):
        """
        Test that submitting valid note data via POST creates
        a new Note object in the database and redirects.
        """
        note_data = {
            "title": "My First Note",
            "content": "This is the content of my first sticky note.",
        }
        response = self.client.post(self.create_url, data=note_data)

        # Should redirect to note list after successful creation
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("note_list"))

        # Note should now exist in the database
        self.assertEqual(Note.objects.count(), 1)
        note = Note.objects.first()
        self.assertEqual(note.title, "My First Note")
        self.assertEqual(note.content, "This is the content of my first sticky note.")

    def test_create_note_with_missing_title(self):
        """
        Test that submitting a note with a missing title
        does not create a note and re-renders the form with errors.
        """
        note_data = {
            "title": "",
            "content": "Content without a title.",
        }
        response = self.client.post(self.create_url, data=note_data)

        # Should stay on the form page (not redirect)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "notes/note_form.html")

        # No note should have been created
        self.assertEqual(Note.objects.count(), 0)

    def test_create_note_with_missing_content(self):
        """
        Test that submitting a note with missing content
        does not create a note and re-renders the form with errors.
        """
        note_data = {
            "title": "Title Only",
            "content": "",
        }
        response = self.client.post(self.create_url, data=note_data)

        # Should stay on the form page (not redirect)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "notes/note_form.html")

        # No note should have been created
        self.assertEqual(Note.objects.count(), 0)

    def test_created_note_has_auto_timestamp(self):
        """
        Test that a newly created note automatically receives
        a created_at timestamp.
        """
        note_data = {
            "title": "Timestamped Note",
            "content": "This note should have a timestamp.",
        }
        self.client.post(self.create_url, data=note_data)

        note = Note.objects.first()
        self.assertIsNotNone(note.created_at)
