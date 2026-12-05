from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import SMSForm
from .services import send_sms_message

def send_sms_view(request):
    if request.method == 'POST':
        form = SMSForm(request.POST)
        if form.is_valid():
            phone = form.cleaned_data['phone_number']
            body = form.cleaned_data['message']

            result = send_sms_message(phone, body)

            if result.get('success'):
                messages.success(request, result.get('message', 'SMS submitted to provider.'))
                return redirect('send_sms')
            else:
                messages.error(request, result.get('message', 'Failed to send SMS.'))
        else:
            messages.error(request, 'Please fix the validation errors below.')
    else:
        form = SMSForm()

    return render(request, 'sms_app/index.html', {'form': form})