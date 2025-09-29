from django.contrib import messages
import requests
from django.core.paginator import Paginator, EmptyPage, InvalidPage
from django.shortcuts import render, redirect
from rest_framework import generics, permissions
from rest_framework.permissions import AllowAny

from .forms import *
from .models import *
from .serializers import *



class destinationcreate(generics.ListCreateAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer
    lookup_field = "id"
    permission_classes = [AllowAny]

class destinationdetail(generics.RetrieveAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer
    lookup_field = "id"

class destinationupdate(generics.RetrieveUpdateAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer
    lookup_field = "id"

class destinationdelete(generics.DestroyAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer
    lookup_field = "id"


class destinationsearch(generics.ListAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer
    lookup_field = "id"

    def get_queryset(self):
        name=self.kwargs.get('name')
        return Destination.objects.filter(name__icontains=name)

def create_destination_view(request):
    if request.method == "POST":
        form = DestinationForm(request.POST)
        image_form = DestinationImageForm(request.POST, request.FILES)

        if form.is_valid():
            destination = form.save()

            # Save multiple images manually
            for file in request.FILES.getlist('image'):
                DestinationImage.objects.create(destination=destination, image=file)

            messages.success(request, "Destination created successfully")
            return redirect('index')
        else:
            messages.error(request, "Invalid form submission")
    else:
        form = DestinationForm()
        image_form = DestinationImageForm()

    return render(request, 'create_destinations.html', {'form': form, 'image_form': image_form})


def detail_destination_view(request, id):
    api_url = f"http://127.0.0.1:8000/api/detail/{id}/"
    response = requests.get(api_url)

    destination = None
    if response.status_code == 200:
        destination = response.json()

    return render(request, "destination_detail.html", {"destination": destination})


def update_destination_view(request, id):
    if request.method == "POST":
        api_url = f"http://127.0.0.1:8000/api/update/{id}/"

        data = {
            'name': request.POST.get('name'),
            'weather': request.POST.get('weather'),
            'state': request.POST.get('state'),
            'district': request.POST.get('district'),
            'google_map_link': request.POST.get('google_map_link'),
            'description': request.POST.get('description'),
        }

        # ✅ Handle multiple images
        files = []
        if request.FILES.getlist('images'):   # 'images' must match your form input name
            for image in request.FILES.getlist('images'):
                files.append(('images', (image.name, image.read(), image.content_type)))

        if files:
            response = requests.patch(api_url, data=data, files=files)
        else:
            response = requests.patch(api_url, data=data)

        print("API response:", response.status_code, response.text)  # Debugging

        if response.status_code in [200, 202]:
            messages.success(request, 'Destination updated successfully')
            return redirect('/')
        else:
            messages.error(request, f'Error during API request: {response.status_code} {response.text}')

    return render(request, 'destination_update.html')


def index(request):
    if request.method == "POST":
        search = request.POST['search']
        destinations = Destination.objects.filter(name__icontains=search)
    else:
        destinations = Destination.objects.all()

    paginator = Paginator(destinations, 6)
    page = request.GET.get('page', 1)
    try:
        destinations = paginator.page(page)
    except (EmptyPage, InvalidPage):
        destinations = paginator.page(paginator.num_pages)

    return render(request, 'index.html', {'destinations': destinations})

def fetch_destinations(request, id):
    api_url = f"http://127.0.0.1:8000/api/detail/{id}/"
    response = requests.get(api_url)
    if response.status_code == 200:
        data = response.json()
        description = data['description']
        return render(request, "destination_fetch.html", {'name': id, 'description': description})
    return render(request, 'destination_fetch.html')

def delete_destination_view(request, id):
    api_url = f"http://127.0.0.1:8000/api/delete/{id}/"
    response = requests.delete(api_url)
    if response.status_code in [200, 204]:
        messages.success(request, f"Destination {id} deleted successfully")
    else:
        messages.error(request, f"Delete failed. Status: {response.status_code}")
    return redirect('/')






