from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView
from django.shortcuts import render, get_object_or_404, redirect
from .models import Note, Author
from .forms import NoteForm

def note_list(request):
    """
    View to display a list of all Notes.
    :param request: HTTP request object.
    :return: Rendered template with a list of Notes.
    """
    notes = Note.objects.all()
 # Creating a context dictionary to pass data
    context = {
    "notes": notes,
    "page_title": "List of Sticky Notes",
    }
    return render(request, "notes/note_list.html", context)

def note_detail(request, pk):
    """
    View to display details of a specific Note.
    :param request: HTTP request object.
    :param pk: Primary key of the Note.
    :return: Rendered template with details of the specified Note.
    """

    note = get_object_or_404(Note, pk=pk)
    return render(request, "notes/note_detail.html", {"note": note})

def note_create(request):
    """
    View to create a new Note.
    :param request: HTTP request object.
    :return: Rendered template for creating a new Note.
    """

    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)

            new_author_name = form.cleaned_data.get("new_author")
            if new_author_name:
                author, created = Author.objects.get_or_create(name=new_author_name)
                note.author = author

            note.save()
            return redirect("note_list")
    else:
        form = NoteForm()
    return render(request, "notes/note_form.html", {"form": form})
    
def note_update(request, pk):
    """
    View to update an existing Note.
    :param request: HTTP request object.
    :param pk: Primary key of the Note to be updated.
    :return: Rendered template for updating the specified Note.
    """

    note = get_object_or_404(Note, pk=pk)
    if request.method == "POST":
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            note = form.save(commit=False)

            new_author_name = form.cleaned_data.get("new_author")
            if new_author_name:
                author, created = Author.objects.get_or_create(name=new_author_name)
                note.author = author                

            note.save()
            return redirect("note_list")
    else:
        form = NoteForm(instance=note)
    return render(request, "notes/note_form.html", {"form": form})
    
def note_delete(request, pk):
    """
    View to delete an existing Note.
    :param request: HTTP request object.
    :param pk: Primary key of the Note to be deleted.
    :return: Redirect to the Note list after deletion.
    """

    note = get_object_or_404(Note, pk=pk)
    note.delete()
    return redirect("note_list")

class NoteCreateView(CreateView):
    model = Note
    form_class = NoteForm
    template_name = "notes/note_form.html"
    success_url = reverse_lazy("note_list")

    def form_valid(self, form):
        new_author_name = form.cleaned_data.get("new_author")

        if new_author_name:
            author, created = Author.objects.get_or_create(name=new_author_name)
            form.instance.author = author

        return super().form_valid(form)


class NoteUpdateView(UpdateView):
    model = Note
    form_class = NoteForm
    template_name = "notes/note_form.html"
    success_url = reverse_lazy("note_list")

    def form_valid(self, form):
        new_author_name = form.cleaned_data.get("new_author")

        if new_author_name:
            author, created = Author.objects.get_or_create(name=new_author_name)
            form.instance.author = author

        return super().form_valid(form)












