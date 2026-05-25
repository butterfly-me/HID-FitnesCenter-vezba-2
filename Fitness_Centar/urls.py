"""
URL configuration for Fitness_Centar project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
import Fitness_Centar_APP.views as fitnes_views

urlpatterns = [
    path('', fitnes_views.index, name='home'),
# 1. Админ панел
    path('admin/', admin.site.urls),
# 2. Почетна страница (localhost:8000/index/)
    path('index/', fitnes_views.index, name='index'),
# 3. Додавање (localhost:8000/add/)
    path('index/', fitnes_views.add, name='add'),
# 4. Детали за одреден тренинг/член (localhost:8000/details/5/)
    path('details/<int:id>/', fitnes_views.details, name='details'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
