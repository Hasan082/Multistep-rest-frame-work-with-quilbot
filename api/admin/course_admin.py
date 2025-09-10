from django.contrib import admin
from ..models.course_models import Course, CourseStep


class CourseStepInline(admin.TabularInline):
    model = CourseStep
    extra = 1 
    fields = ['order', 'title', 'description'] 


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'description')
    search_fields = ('title',)
    inlines = [CourseStepInline] 
