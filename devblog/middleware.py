import os
from django.http import HttpResponseForbidden

class AdminIPRestrictMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        allowed = os.getenv('ADMIN_ALLOWED_IPS', '')
        self.allowed_ips = {ip.strip() for ip in allowed.split(',') if ip.strip()}

    def __call__(self, request):
        if request.path.startswith('/admin'):
            ip = request.META.get('REMOTE_ADDR')
            if self.allowed_ips and ip not in self.allowed_ips and not request.user.is_superuser:
                return HttpResponseForbidden("Admin area is restricted by IP.")
        return self.get_response(request)
