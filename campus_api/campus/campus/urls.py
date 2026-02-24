from django.contrib import admin
from django.urls import path, include

from rest_framework.routers import DefaultRouter

from assignments.views import AssignmentViewSet

from students.views import RegisterView

from rest_framework_simplejwt.views import TokenObtainPairView


router = DefaultRouter()

router.register('assignments', AssignmentViewSet)


urlpatterns = [

    path('admin/', admin.site.urls),

    path('api/register/', RegisterView.as_view()),

    path('api/login/', TokenObtainPairView.as_view()),

    path('api/', include(router.urls)),
]