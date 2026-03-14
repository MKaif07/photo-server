from django.urls import path
from .views import upload_photo, gallery, photo_list

# urlpatterns = [
#     path("upload/", upload_photo, name="upload_photo"),
# ]


from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # path("admin/", admin.site.urls),
    path("", upload_photo, name="upload"),
    path("gallery/", gallery, name="gallery"),
    path("api/photos/", photo_list, name="photo_list")
    # path("upload/", upload_photo, name="upload_photo"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

