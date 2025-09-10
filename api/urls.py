from rest_framework import routers
from .views.course_views import CourseViewSet

router = routers.DefaultRouter()
router.register(r'courses', CourseViewSet)


urlpatterns = [
    
] + router.urls
