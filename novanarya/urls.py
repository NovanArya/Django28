from django.contrib import admin
from django.urls import path, include # Tambahkan 'include' di sini

urlpatterns = [
    path('admin/', admin.site.urls),
    # Tambahkan baris ini untuk menghubungkan ke app todo
    path('todo/', include('todo.urls')), 
]