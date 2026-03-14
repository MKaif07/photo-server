from django.shortcuts import render
from django.core.paginator import Paginator
# Create your views here.
from django.http import JsonResponse
from .models import Photo

def upload_photo(request):
    if request.method == "POST" and request.FILES.get("images"):
        files = request.FILES.getlist("images")
        # input(len(files))
        photos = []
        # Photo.objects.create(image=image) 
        for img_file in files:
            photo = Photo.objects.create(image=img_file)
            photos.append(photo.id)

        return JsonResponse({
            "status":"Success",
            "uploaded": len(photos)
            })
    elif request.method == "GET":
        return render(request, "uploader/upload.html")
    return JsonResponse({"error":"Invalid request"}, status = 400)

def gallery(request):
    photos = Photo.objects.all().order_by("-uploaded_at")
    return render(request, "uploader/gallery.html", {"photos":photos})

def photo_list(request):
    page = int(request.GET.get("page", 1))
    photos = Photo.objects.all()
    paginator = Paginator(photos, 50)
    page_obj = paginator.get_page(page)

    data = []

    for photo in page_obj:
        data.append({
            "id": photo.id,
            "url": photo.image.url
        })

    return JsonResponse({
        "photos":data,
        "has_next": page_obj.has_next()
    })