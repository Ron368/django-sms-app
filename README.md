# Django SMS Sender

Django SMS Sender is a web application that lets users enter an international phone number and an SMS message, preview the message, and submit it to the TextBee SMS gateway. The application validates form input before making an HTTP request to the provider.

## Group Members and Responsibilities

| Group Member | Assigned Responsibility |
| --- | --- |
| [Christopher Sanico] | Django project setup, views, URLs, and application logic |
| [Ronald Aguillas] | User interface, forms, validation, and user feedback |
| [Mae Kyla L. Allorin] | TextBee API integration and SMS service logic, testing, documentation, and demonstration |

## Main Features

- Send SMS messages through the TextBee REST API.
- Live recipient and message preview.
- Character count and estimated SMS segment count.
- International phone-number validation using E.164 format.
- Message validation for empty or whitespace-only content.
- Success and error notifications displayed in the web interface.
- Missing, malformed, provider, and network error handling.
- Automated unit tests for SMS service configuration and provider responses.

## Technologies and Dependencies

- Python 3.14
- Django 6.1.4
- SQLite 3
- TextBee SMS REST API
- Requests
- python-dotenv
- HTML, CSS, and JavaScript

Python dependencies are listed in `requirements.txt`, including Django, Requests, python-dotenv, PyJWT, aiohttp, and supporting HTTP/network packages.

## Installation and Setup

### 1. Create and activate a virtual environment

```powershell
cd django-sms-app-main
django-sms-app-main
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Initialize the database

```powershell
python manage.py migrate
```

A SQLite database is configured at `db.sqlite3`.

## Configuring the SMS Provider

The application uses TextBee. Create or obtain a TextBee account and API key, then add it to a `.env` file in the project root:

```dotenv
TEXTBEE_API_KEY=txb_t5T8••••h0AD
TEXTBEE_API_URL=https://api.textbee.dev/api/v1/gateway/send-sms
```

Use an international phone number in E.164 format, for example `+639171234567`. The provider or phone must be registered and configured to accept outgoing SMS as required by TextBee.


## Running the Application

Start the Django development server:

```powershell
python manage.py runserver
```

Open http://127.0.0.1:8000/ in a browser.

Enter a valid recipient number and message, then select **Send SMS**. Success or provider errors will appear above the form.

For a specific local address:

```powershell
python manage.py runserver 127.0.0.1:8000
```

## Testing Procedures and Results

Run the complete Django test suite:

```powershell
python manage.py test
```

The automated tests verify:

1. A missing TextBee API key returns a configuration error and does not call the provider.
2. A successful mocked TextBee response is reported as successful.
3. An invalid non-ASCII API key is rejected before an HTTP request is made.

Current result:

```text
Found 3 test(s).
System check identified no issues (0 silenced).
...
Ran 3 tests in 0.015s
OK
```

Tests use mocked HTTP calls and do not send real SMS messages. For end-to-end verification, configure a valid TextBee API key and send a test SMS to a number you control. Also manually verify:

- Invalid local and international phone numbers are rejected.
- Empty and whitespace-only messages are rejected.
- The live preview and character counter update correctly.
- Provider failures and network failures produce visible error messages.

## Known Limitations

- SMS delivery depends on the availability and configuration of the external TextBee service.
- The application does not persist sent-message history or delivery status.
- No delivery receipt or per-recipient status polling is implemented.
- Provider requests are synchronous, so slow or unavailable services can delay the response.
- The form estimates 160 characters per SMS segment; Unicode and provider-specific encoding may produce different actual segment counts.
- The Django development server and current settings are intended for development, not public production deployment.
- Django debug mode is enabled and the default secret key must be changed before production use.
- Multiple recipients are not supported by the form; the service sends to one recipient per request.



