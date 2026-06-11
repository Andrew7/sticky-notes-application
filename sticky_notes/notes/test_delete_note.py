"""
I used Anthropic Claude (2026) (Accessed 09 June 2026) to generate these test cases
Using CRUD framework for testing

Use Case Test 4: Delete a Note
Tests that a user can successfully delete an existing
sticky note and that it is removed from the database.
"""

from django.test import TestCase, Client
from django.urls import reverse
from notes.models import Note


class DeleteNoteTestCase(TestCase):
    """Tests for the Delete Note use case."""

    def setUp(self):
        """Create sample notes and set up the test client."""
        self.client = Client()

        self.note1 = Note.objects.create(
            title="Note to Delete",
            content="This note will be deleted.",
        )
        self.note2 = Note.objects.create(
            title="Note to Keep",
            content="This note should remain after deletion.",
        )
        self.delete_url = reverse("note_delete", kwargs={"pk": self.note1.pk})

    def test_delete_note_removes_from_database(self):
        """
        Test that sending a POST request to the delete URL
        removes the note from the database entirely.
        """
        self.assertEqual(Note.objects.count(), 2)

        response = self.client.post(self.delete_url)

        # Note count should have decreased by 1
        self.assertEqual(Note.objects.count(), 1)

        # The deleted note should no longer exist
        self.assertFalse(Note.objects.filter(pk=self.note1.pk).exists())

    def test_delete_note_redirects_to_list(self):
        """
        Test that after deleting a note the user is
        redirected back to the note list page.
        """
        response = self.client.post(self.delete_url)
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("note_list"))

    def test_delete_does_not_remove_other_notes(self):
        """
        Test that deleting one note does not affect
        other notes in the database.
        """
        self.client.post(self.delete_url)

        # note2 should still exist
        self.assertTrue(Note.objects.filter(pk=self.note2.pk).exists())
        remaining = Note.objects.get(pk=self.note2.pk)
        self.assertEqual(remaining.title, "Note to Keep")

    def test_delete_nonexistent_note_returns_404(self):
        """
        Test that attempting to delete a note with a
        non-existent primary key returns a 404 status code.
        """
        url = reverse("note_delete", kwargs={"pk": 9999})
        response = self.client.post(url)
        self.assertEqual(response.status_code, 404)

    def test_deleted_note_not_visible_on_list(self):
        """
        Test that after deletion the note's title no longer
        appears on the note list page.
        """
        self.client.post(self.delete_url)

        response = self.client.get(reverse("note_list"))
        self.assertNotContains(response, "Note to Delete")

    def test_remaining_note_still_visible_after_delete(self):
        """
        Test that the note list still displays the remaining
        note after another note has been deleted.
        """
        self.client.post(self.delete_url)

        response = self.client.get(reverse("note_list"))
        self.assertContains(response, "Note to Keep")
