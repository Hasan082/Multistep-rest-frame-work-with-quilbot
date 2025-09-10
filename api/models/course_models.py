from django.db import models
from django_quill.fields import QuillField

class Course(models.Model):
    """Top-level course model"""
    title = models.CharField(max_length=255)
    description = QuillField(blank=True, null=True)
    course_image = models.ImageField(upload_to='course_images/', null=True, blank=True)

    def __str__(self):
        return self.title


class CourseStep(models.Model):
    """Each step/module in a course (like Course 1, 2, 3 in timeline)"""
    course = models.ForeignKey(Course, related_name="steps", on_delete=models.CASCADE)
    order = models.PositiveIntegerField()
    title = models.CharField(max_length=255)
    description = QuillField(blank=True, null=True)


    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.course.title} - Step {self.order}: {self.title}"