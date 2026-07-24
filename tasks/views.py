from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .forms import SignUpForm, TaskForm
from .models import Task


def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # auto-login after registering
            return redirect("task_list")
    else:
        form = SignUpForm()
    return render(request, "tasks/signup.html", {"form": form})


class OwnerQuerysetMixin(LoginRequiredMixin):
    """
    Shared logic for every view below: a user should only ever see
    or edit THEIR OWN tasks. Rather than repeating this filter in
    every view, we put it in a mixin (a small reusable class) --
    this is OOP composition, and it's also how you prevent one user
    from editing another user's data (a real security concern).
    """

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)


class TaskListView(OwnerQuerysetMixin, ListView):
    model = Task
    template_name = "tasks/task_list.html"
    context_object_name = "tasks"
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset()

        status = self.request.GET.get("status")
        priority = self.request.GET.get("priority")
        search = self.request.GET.get("q")

        if status:
            qs = qs.filter(status=status)
        if priority:
            qs = qs.filter(priority=priority)
        if search:
            qs = qs.filter(title__icontains=search)

        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["status_choices"] = Task.Status.choices
        context["priority_choices"] = Task.Priority.choices
        return context


class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    form_class = TaskForm
    template_name = "tasks/task_form.html"
    success_url = reverse_lazy("task_list")

    def form_valid(self, form):
        form.instance.owner = self.request.user  # scope the new task to the logged-in user
        return super().form_valid(form)


class TaskUpdateView(OwnerQuerysetMixin, UpdateView):
    model = Task
    form_class = TaskForm
    template_name = "tasks/task_form.html"
    success_url = reverse_lazy("task_list")


class TaskDeleteView(OwnerQuerysetMixin, DeleteView):
    model = Task
    template_name = "tasks/task_confirm_delete.html"
    success_url = reverse_lazy("task_list")


@login_required
def toggle_complete(request, pk):
    """A small non-class-based view, showing the alternative to CBVs."""
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    task.status = (
        Task.Status.COMPLETED if task.status != Task.Status.COMPLETED else Task.Status.PENDING
    )
    task.save()
    return redirect("task_list")
