# Notes/forms.py
from django import forms
from .models import Note
class NoteForm(forms.ModelForm):
    new_author = forms.CharField(
        required=False,
        label="Add new author",
        help_text="Enter a new author name if no in the list"
    )
    class Meta:
        model = Note
        fields = ["title", "content", "author", "new_author"]

    """
    Form for creating and updating Note objects.
    Fields:
    - title: CharField for the Note title.
    - content: TextField for the Note content.
    Meta class:
    - Defines the model to use (Note) and the fields to include in the
    form.
    :param forms.ModelForm: Django's ModelForm class.
    """

