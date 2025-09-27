from django.test import TestCase, Client
from unittest.mock import patch

class WeatherViewTests(TestCase):
    def setUp(self):
        self.client = Client()

    @patch('weather.views.get_weather_from_api')
    def test_weather_view_returns_mocked_temperature(self, mock_get_weather):
        mock_get_weather.return_value = 25
        response = self.client.get('/weather/London/')
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"city": "London", "temperature": 25})

    @patch('weather.views.get_weather_from_api')
    def test_weather_view_handles_invalid_city(self, mock_get_weather):
        mock_get_weather.return_value = None
        response = self.client.get('/weather/InvalidCity/')
        self.assertEqual(response.status_code, 404)
        self.assertJSONEqual(response.content, {"error": "City not found"})
