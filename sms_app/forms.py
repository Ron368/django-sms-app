import re
from django import forms

class SMSForm(forms.Form):
    phone_number = forms.CharField(
        label="Recipient Phone Number",
        max_length=20,
        widget=forms.TextInput(attrs={
            'placeholder': '+639171234567',
            'class': 'form-input',
            'id': 'id_phone_number',
        }),
        error_messages={
            'required': 'Please enter a recipient phone number.',
        }
    )
    message = forms.CharField(
        label="Message",
        max_length=320,
        widget=forms.Textarea(attrs={
            'placeholder': 'Type your SMS message here...',
            'rows': 4,
            'class': 'form-textarea',
            'id': 'id_message',
            'maxlength': '320',
        }),
        error_messages={
            'required': 'Message cannot be empty.',
        }
    )

    def clean_phone_number(self):
        phone = self.cleaned_data.get('phone_number', '').strip()
        # E.164 format: starts with +, followed by 10 to 15 digits
        if not re.match(r'^\+[1-9]\d{9,14}$', phone):
            raise forms.ValidationError(
                'Invalid phone number format. Use international format (e.g., +639171234567).'
            )
        return phone

    def clean_message(self):
        msg = self.cleaned_data.get('message', '').strip()
        if not msg:
            raise forms.ValidationError('Message cannot contain only spaces.')
        return msg