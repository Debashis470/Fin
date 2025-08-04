from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

# Root path response
def root_message(request):
    return JsonResponse({'message': 'Welcome to the Django API backend'})

urlpatterns = [
    path('', root_message),  # now http://127.0.0.1:8000/ works!
    path('admin/', admin.site.urls),
    path('api/', include('accounts.urls')),  # routes /api/register, /api/login, etc.
]
