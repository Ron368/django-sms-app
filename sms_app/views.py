from django.shortcuts import render
from .services import send_sms_message

def send_sms_view(request):
    context = {}

    if request.method == 'POST':
        phone_number = request.POST.get('phone_number', '').strip()
        message_body = request.POST.get('message', '').strip()

        result = send_sms_message(phone_number, message_body)
        context['result'] = result

    return render(request, 'sms_app/index.html', context)