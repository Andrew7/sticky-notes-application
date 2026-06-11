"""
I used Anthropic Claude (2026) (Accessed 09 June 2026) to generate these test cases
Using CRUD framework for testing

Use Case Test 3: Update a Note
Tests that a user can successfully edit and update
an existing sticky note with new data.
"""

from django.test import TestCase, Client
from django.urls import reverse
from notes.models import Note


class UpdateNoteTestCase(TestCase):
    """Tests for the Update Note use case."""

    def setUp(self):
        """Create a sample note and set up the test client."""
        self.client = Client()

        self.note = Note.objects.create(
            title="Original Title",
            content="Original content of this note.",
        )
        self.update_url = reverse("note_update", kwargs={"pk": self.note.pk})

    def test_update_note_page_loads(self):
        """
        Test that the update/edit form page loads successfully
        with a GET request (HTTP 200).
        """
        response = self.client.get(self.update_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "notes/note_form.html")

    def test_update_page_is_prepopulated(self):
        """
        Test that the edit form is pre-populated with
        the existing note's title and content.
        """
        response = self.client.get(self.update_url)
        self.assertContains(response, "Original Title")
        self.assertContains(response, "Original content of this note.")

    def test_update_note_with_valid_data(self):
        """
        Test that submitting updated data via POST correctly
        updates the note in the database and redirects to the list.
        """
        updated_data = {
            "title": "Updated Title",
            "content": "Updated content for this note.",
        }
        response = self.client.post(self.update_url, data=updated_data)

        # Should redirect to note list after successful update
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("note_list"))

        # Fetch updated note from DB and verify changes
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, "Updated Title")
        self.assertEqual(self.note.content, "Updated content for this note.")

    def test_update_note_with_missing_title(self):
        """
        Test that submitting an update with a blank title
        does not update the note and re-renders the form.
        """
        updated_data = {
            "title": "",
            "content": "Content without a title.",
        }
        response = self.client.post(self.update_url, data=updated_data)

        # Should stay on form page, not redirect
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "notes/note_form.html")

        # Original note should be unchanged
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, "Original Title")

    def test_update_note_count_stays_the_same(self):
        """
        Test that updating a note does not create a duplicate —
        the total note count should remain at 1.
        """
        updated_data = {
            "title": "Updated Title",
            "content": "Updated content.",
        }
        self.client.post(self.update_url, data=updated_data)
        self.assertEqual(Note.objects.count(), 1)

    def test_update_nonexistent_note_returns_404(self):
        """
        Test that attempting to update a note with an invalid
        primary key returns a 404 status code.
        """
        url = reverse("note_update", kwargs={"pk": 9999})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)
