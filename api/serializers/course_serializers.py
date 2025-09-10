from rest_framework import serializers
from ..models.course_models import Course, CourseStep


class CourseStepSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseStep
        fields = ["order", "title", "description"]


class CourseSerializer(serializers.ModelSerializer):
    timelines = CourseStepSerializer(many=True, read_only=True)

    class Meta:
        model = Course
        fields = ["id", "title", "description", "timelines"]
