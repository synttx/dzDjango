from django.test import TestCase
from django.urls import reverse
from .models import Restaurant
from .forms import RestaurantForm

class RestaurantTests(TestCase):
    def setUp(self):
        self.restaurant1 = Restaurant.objects.create(
            name="Італійський Дворик",
            specialization="італійська",
            address="вул. Володимирська, 12",
            website="https://italy.com.ua",
            phone="+380441112233"
        )
        self.restaurant2 = Restaurant.objects.create(
            name="Суші Шеф",
            specialization="японська",
            address="просп. Шевченка, 45",
            website="https://sushichef.ua",
            phone="+380444445566"
        )

    def test_restaurant_model_creation(self):
        restaurant = Restaurant.objects.get(name="Італійський Дворик")
        self.assertEqual(restaurant.specialization, "італійська")
        self.assertEqual(str(restaurant), "Італійський Дворик")

    def test_restaurant_list_view(self):
        response = self.client.get(reverse('restaurant_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Італійський Дворик")
        self.assertContains(response, "Суші Шеф")

    def test_restaurant_search_specialization(self):
        response = self.client.get(reverse('restaurant_list'), {'specialization': 'італійська'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Італійський Дворик")
        self.assertNotContains(response, "Суші Шеф")

        response = self.client.get(reverse('restaurant_list'), {'specialization': 'японська'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Суші Шеф")
        self.assertNotContains(response, "Італійський Дворик")

    def test_restaurant_add_post(self):
        data = {
            'name': 'Сіль та Перець',
            'specialization': 'сімейна',
            'address': 'вул. Соборна, 8',
            'website': 'https://saltandpepper.ua',
            'phone': '+380447778899'
        }
        response = self.client.post(reverse('restaurant_add'), data)
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Restaurant.objects.filter(name='Сіль та Перець').exists())

    def test_restaurant_edit_post(self):
        data = {
            'name': 'Італійський Дворик Реновація',
            'specialization': 'італійська преміум',
            'address': 'вул. Володимирська, 12, оф. 1',
            'website': 'https://italy.com.ua',
            'phone': '+380441112233'
        }
        response = self.client.post(
            reverse('restaurant_edit', kwargs={'pk': self.restaurant1.pk}),
            data
        )
        self.assertEqual(response.status_code, 302)
        self.restaurant1.refresh_from_db()
        self.assertEqual(self.restaurant1.name, 'Італійський Дворик Реновація')
        self.assertEqual(self.restaurant1.specialization, 'італійська преміум')

    def test_restaurant_delete_post(self):
        pk = self.restaurant2.pk
        response = self.client.post(reverse('restaurant_delete', kwargs={'pk': pk}))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Restaurant.objects.filter(pk=pk).exists())
