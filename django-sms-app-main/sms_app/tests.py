from unittest.mock import patch

from django.test import SimpleTestCase

from .services import send_sms_message


class TextBeeServiceTests(SimpleTestCase):
    @patch.dict('os.environ', {'TEXTBEE_API_KEY': ''}, clear=False)
    def test_missing_api_key_returns_configuration_error(self):
        result = send_sms_message('+639171234567', 'Hello')

        self.assertFalse(result['success'])
        self.assertEqual(result['status'], 'configuration_error')

    @patch.dict('os.environ', {'TEXTBEE_API_KEY': 'txb_test_key'}, clear=False)
    @patch('sms_app.services.requests.post')
    def test_successful_provider_response(self, mock_post):
        mock_post.return_value.ok = True
        mock_post.return_value.status_code = 200
        mock_post.return_value.json.return_value = {'message': 'SMS queued'}

        result = send_sms_message('+639171234567', 'Hello')

        self.assertTrue(result['success'])
        mock_post.assert_called_once()

    @patch.dict('os.environ', {'TEXTBEE_API_KEY': 'txb_invalid••••key'}, clear=False)
    @patch('sms_app.services.requests.post')
    def test_non_ascii_api_key_is_rejected(self, mock_post):
        result = send_sms_message('+639171234567', 'Hello')

        self.assertFalse(result['success'])
        self.assertEqual(result['status'], 'configuration_error')
        mock_post.assert_not_called()
