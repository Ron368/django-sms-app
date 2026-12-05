import os

import requests
from dotenv import load_dotenv


load_dotenv()

TEXTBEE_API_URL = os.getenv(
    'TEXTBEE_API_URL',
    'https://api.textbee.dev/api/v1/gateway/send-sms',
)


def send_sms_message(recipient_number: str, message_body: str) -> dict:
    """Send an SMS through the TextBee REST API."""
    api_key = os.getenv('TEXTBEE_API_KEY', '').strip()

    if not api_key:
        return {
            'success': False,
            'status': 'configuration_error',
            'message': 'TextBee is not configured. Set TEXTBEE_API_KEY in your .env file.',
        }

    if not api_key.isascii():
        return {
            'success': False,
            'status': 'configuration_error',
            'message': 'The TextBee API key is invalid. Replace the masked or corrupted key in .env with the complete key from your TextBee dashboard.',
        }

    try:
        response = requests.post(
            TEXTBEE_API_URL,
            headers={'x-api-key': api_key},
            json={'recipients': [recipient_number], 'message': message_body},
            timeout=20,
        )

        try:
            data = response.json()
        except ValueError:
            data = {}

        if response.ok:
            provider_message = None
            if isinstance(data, dict):
                provider_message = data.get('message')
                nested_data = data.get('data')
                if not provider_message and isinstance(nested_data, dict):
                    provider_message = nested_data.get('message')

            return {
                'success': True,
                'status': 'submitted',
                'message': provider_message or f'SMS submitted to TextBee for {recipient_number}.',
            }

        error_message = (
            data.get('message')
            or data.get('error')
            or f'TextBee returned HTTP {response.status_code}.'
        ) if isinstance(data, dict) else f'TextBee returned HTTP {response.status_code}.'

        return {
            'success': False,
            'status': 'provider_error',
            'message': str(error_message),
        }

    except requests.RequestException as exc:
        return {
            'success': False,
            'status': 'network_error',
            'message': f'Could not connect to TextBee: {exc}',
        }