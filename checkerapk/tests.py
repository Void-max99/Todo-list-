from django.test import TestCase
from django.urls import reverse
from .models import Task

class TodoTests(TestCase):
    def test_index_view(self):
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Todo List")

    def test_add_task(self):
        response = self.client.post(reverse('add_task'), {'title': 'Test Task'})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Task.objects.count(), 1)
        self.assertEqual(Task.objects.first().title, 'Test Task')

    def test_toggle_task(self):
        task = Task.objects.create(title='Toggle Me')
        response = self.client.post(reverse('toggle_task', args=[task.id]))
        self.assertEqual(response.status_code, 302)
        task.refresh_from_db()
        self.assertTrue(task.completed)

    def test_delete_task(self):
        task = Task.objects.create(title='Delete Me')
        response = self.client.post(reverse('delete_task', args=[task.id]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Task.objects.count(), 0)
