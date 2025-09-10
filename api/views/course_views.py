from rest_framework import viewsets
from ..models.course_models import Course
from ..serializers.course_serializers import CourseSerializer


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.prefetch_related("steps").all()
    serializer_class = CourseSerializer
