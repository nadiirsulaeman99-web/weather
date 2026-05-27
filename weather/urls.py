from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf.urls import handler404

handler404= 'weather_app.views.page404'
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('weather_app.urls')),
    path('users/', include('users.urls')),

]


