from datetime import date, timedelta
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Task


class TaskModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="vinay", password="TestPass123!")

    def test_is_overdue_true_for_past_due_pending_task(self):
        task = Task.objects.create(
            owner=self.user, title="Old task", due_date=date.today() - timedelta(days=1)
        )
        self.assertTrue(task.is_overdue)

    def test_is_overdue_false_for_completed_task(self):
        task = Task.objects.create(
            owner=self.user, title="Old but done", due_date=date.today() - timedelta(days=1),
            status=Task.Status.COMPLETED,
        )
        self.assertFalse(task.is_overdue)


class TaskViewTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="vinay", password="TestPass123!")
        self.other_user = User.objects.create_user(username="someone_else", password="TestPass123!")
        self.client.login(username="vinay", password="TestPass123!")

    def test_task_list_requires_login(self):
        self.client.logout()
        response = self.client.get(reverse("task_list"))
        self.assertEqual(response.status_code, 302)  # redirected to login

    def test_user_cannot_see_other_users_tasks(self):
        Task.objects.create(owner=self.other_user, title="Not yours")
        response = self.client.get(reverse("task_list"))
        self.assertNotContains(response, "Not yours")

    def test_create_task(self):
        response = self.client.post(reverse("task_create"), {
            "title": "New task", "priority": "HIGH", "status": "PENDING",
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Task.objects.filter(title="New task", owner=self.user).exists())
