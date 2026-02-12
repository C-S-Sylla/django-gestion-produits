from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('catalogue.urls')),
    path('', RedirectView.as_view(pattern_name='produit_list', permanent=False)),
]