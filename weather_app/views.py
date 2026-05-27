from django.http import HttpResponseRedirect, HttpResponse
from geopy.geocoders import Nominatim
from django.shortcuts import render
from django.urls import reverse
from django.contrib import messages
from .models import weather
import requests


def savedata(request):
    if request.method == 'GET':
        city    = request.GET.get('city')
        if city:
            try:
                geolocator = Nominatim(user_agent='weather_app', timeout=10.0)
                # loaction   = geolocator.geocode([city, country])  # waxa fican inad magalada iyo wadan kaba aad galiso
                loaction   = geolocator.geocode(city)    # hadiikale wa in magala layaqano aytahay.
                if loaction:
                    lat = loaction.latitude
                    lon = loaction.longitude
                else:
                    messages.success(request, ('Fadlan Magaca Iska Sax...'))
                    return HttpResponseRedirect(reverse('weather_app:Home')) 

                # 2. URL-ka iyo xogta aad rabto inad request udirto.
                Url = "https://api.open-meteo.com/v1/forecast"
                param = {
                    'latitude' : lat,
                    'longitude': lon,
                    'current_weather': True,
                }
                # 3. Dir Request-ka
                response = requests.get(url=Url, params=param)
                # 4. Hubi haddii uu guulaystay (Status Code 200)
                if response.status_code == 200:
                    # Xogta u beddel JSON (Dictionary)
                    data = response.json()  
                    # Soo saar xogta aad u baahan tahay
                    current = data['current_weather']
                    temp = current['temperature']
                    win =  current['windspeed']
                    print(temp)
                    print(win)
                    new_data = weather(city_name=city, temperature=temp, windspeed=win)
                    if new_data:
                        new_data.save()
                        print(new_data.windspeed)
            except Exception as e:
                print(f"Error: {e}")

            return HttpResponseRedirect(reverse('weather_app:Home')) 
        else:
            messages.success(request, ('Fadlan Magaca Qor...'))
            return HttpResponseRedirect(reverse('weather_app:Home')) 


def home(request):
    last_data = weather.objects.all().order_by('-created_at').first()
    context = {'last_data':last_data  }
    return render(request, 'pages/home.html', context)


def page404(request, exception):
    # return HttpResponse("Halkan waa bogga 404 ee rasmiga ah!", status=404)
    return render(request, 'page404.html' ,  status=404)