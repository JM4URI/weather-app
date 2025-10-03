import unittest
from unittest.mock import patch, MagicMock
from main import WeatherLogic

class TestWeatherLogic(unittest.TestCase):

    @patch('main.requests.get')
    def test_get_weather_data_success(self, mock_get):
        # Arrange
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "weather": [{"description": "cloudy"}],
            "main": {"temp": 15}
        }
        mock_get.return_value = mock_response

        weather_logic = WeatherLogic(api_key="test_key")

        # Act
        result = weather_logic.get_weather_data("London")

        # Assert
        self.assertEqual(result, {
            "weather": [{"description": "cloudy"}],
            "main": {"temp": 15}
        })
        mock_get.assert_called_once_with(
            "http://api.openweathermap.org/data/2.5/weather",
            params={
                "q": "London",
                "appid": "test_key",
                "units": "metric"
            }
        )

    @patch('main.requests.get')
    def test_get_weather_data_failure(self, mock_get):
        # Arrange
        mock_get.side_effect = requests.exceptions.RequestException("Test error")

        weather_logic = WeatherLogic(api_key="test_key")

        # Act
        result = weather_logic.get_weather_data("London")

        # Assert
        self.assertEqual(result, {"error": "Test error"})

if __name__ == '__main__':
    unittest.main()
