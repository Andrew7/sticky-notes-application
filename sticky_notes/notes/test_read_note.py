"""
I used Anthropic Claude (2026) (Accessed 09 June 2026) to generate these test cases
Using CRUD framework for testing

Use Case Test 2: Read / View Notes
Tests that a user can view the list of all notes and
view the detail page of an individual note.
"""

from django.test import TestCase, Client
from django.urls import reverse
from notes.models import Note


class ReadNoteTestCase(TestCase):
    """Tests for the Read / View Note use case."""

    def setUp(self):
        """Create sample notes and set up the test client."""
        self.client = Client()

        self.note1 = Note.objects.create(
            title="Shopping List",
            content="Milk, Eggs, Bread",
        )
        self.note2 = Note.objects.create(
            title="Meeting Notes",
            content="Discuss project timeline and deliverables.",
        )

    def test_note_list_page_loads(self):
        """
        Test that the note list page loads successfully
        with a 200 status code.
        """
        response = self.client.get(reverse("note_list"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "notes/note_list.html")

    def test_note_list_displays_all_notes(self):
        """
        Test that all notes in the database are displayed
        on the note list page.
        """
        response = self.client.get(reverse("note_list"))
        self.assertContains(response, "Shopping List")
        self.assertContains(response, "Meeting Notes")

    def test_note_detail_page_loads(self):
        """
        Test that the detail page for a specific note
        loads successfully with a 200 status code.
        """
        url = reverse("note_detail", kwargs={"pk": self.note1.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "notes/note_detail.html")

    def test_note_detail_displays_correct_content(self):
        """
        Test that the correct note title and content are shown
        on the note detail page.
        """
        url = reverse("note_detail", kwargs={"pk": self.note1.pk})
        response = self.client.get(url)
        self.assertContains(response, "Shopping List")
        self.assertContains(response, "Milk, Eggs, Bread")

    def test_note_detail_returns_404_for_invalid_pk(self):
        """
        Test that accessing a note detail page with a non-existent
        primary key returns a 404 status code.
        """
        url = reverse("note_detail", kwargs={"pk": 9999})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_note_list_is_empty_when_no_notes_exist(self):
        """
        Test that the note list page loads correctly even
        when there are no notes in the database.
        """
        Note.objects.all().delete()
        response = self.client.get(reverse("note_list"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Note.objects.count(), 0)
