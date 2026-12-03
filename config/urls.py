from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('biblioteca/', include('biblioteca.urls')),
<<<<<<< HEAD
    path('colegio/', include('colegio.urls')),
    path('matriculas/', include('matriculas.urls')),
=======
    path('estudiantes/', include('estudiantes.urls')),
>>>>>>> 9a2c98f5ac3bae929c0f0c049199a3e65ace60e5
]
