from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('ordenes/', include('ordenes.urls')),
    path('', RedirectView.as_view(url='/ordenes/', permanent=False)),
]
