import stripe
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Subscription

stripe.api_key = settings.STRIPE_SECRET_KEY

@csrf_exempt
def stripe_webhook(request):
    payload = request.body
    sig_header = request.META['HTTP_STRIPE_SIGNATURE']
    endpoint_secret = "your_webhook_secret"
    
    try:
        event = stripe.Webhook.construct_event(payload, sig_header, endpoint_secret)
    except stripe.error.SignatureVerificationError:
        return JsonResponse({'error': 'Invalid signature'}, status=400)

    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        stripe_session_id = session['id']
        subscription = Subscription.objects.filter(stripe_session_id=stripe_session_id).first()
        if subscription:
            subscription.active = True
            subscription.save()
            user = subscription.user
            user.is_subscribed = True
            user.subscription_expiry = subscription.end_date
            user.save()

    return JsonResponse({'status': 'success'})
