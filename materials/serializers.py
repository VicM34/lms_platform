from rest_framework import serializers
from .models import Course, Lesson


class CourseSerializer(serializers.ModelSerializer):
    """
    Serializer for Course model
    """
    class Meta:
        model = Course
        fields = ['id', 'title', 'preview', 'description']


class LessonSerializer(serializers.ModelSerializer):
    """
    Serializer for Lesson model
    """
    course_title = serializers.CharField(source='course.title', read_only=True)

    class Meta:
        model = Lesson
        fields = ['id', 'title', 'description', 'preview', 'video_url', 'course', 'course_title']