from .models import (UserProfile, Category, Course, Lessons, Assignment,
                     WhoPassedTest, Exam, Questions, Variants, Certificate, Review)
from rest_framework import serializers


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username']

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class LessonsSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lessons
        fields = ['id', 'title', 'video', 'video_url', 'content']

class ReviewListSerializers(serializers.ModelSerializer):
    user = UserProfileSerializer()

    class Meta:
        model = Review
        fields = ['id', 'user', 'comment', 'stars']


class CourseListSerializer(serializers.ModelSerializer):
    category = CategorySerializer()
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = ['id', 'category', 'course_name', 'price', 'get_avg_rating', 'get_count_rating']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_rating(self, obj):
        return obj.get_count_rating()

class CourseDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer()
    teacher = UserProfileSerializer()
    lessons_course =  LessonsSimpleSerializer(read_only=True, many=True)
    reviews = ReviewListSerializers(read_only=True, many=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = ['id', 'category', 'course_name', 'get_avg_rating', 'get_count_rating', 'teacher', 'level', 'description', 'created_at',
                  'updated_at', 'lessons_course', 'reviews']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_rating(self, obj):
        return obj.get_count_rating()

class CourseCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'category', 'course_name', 'teacher', 'level', 'price', 'description', 'created_at',
                  'updated_at']

class LessonsCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lessons
        fields = '__all__'


class AssignmentSerializer(serializers.ModelSerializer):
    course = CourseListSerializer()

    class Meta:
        model = Assignment
        fields = ['id', 'title', 'description', 'due_data', 'course']

class WhoPassedTestSerializer(serializers.ModelSerializer):
    student = UserProfileSerializer()
    assignment = AssignmentSerializer()

    class Meta:
        model = WhoPassedTest
        fields = ['id', 'student', 'assignment', 'solution_file', 'solution_url']

class ExamSerializer(serializers.ModelSerializer):
    course = CourseListSerializer()

    class Meta:
        model = Exam
        fields = ['id', 'title', 'duration', 'course']


class QuestionsListSerializer(serializers.ModelSerializer):
    exam = ExamSerializer()

    class Meta:
        model = Questions
        fields = ['id', 'exam', 'question_title']

class VariantsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Variants
        fields = ['id', 'variant']

class QuestionsDetailSerializer(serializers.ModelSerializer):
    exam = ExamSerializer()
    variants_question = VariantsSerializer(read_only=True, many=True)

    class Meta:
        model = Questions
        fields = ['id', 'exam', 'question_title', 'variants_question']


class CertificateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Certificate
        fields = '__all__'

class ReviewCreateSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'user', 'course', 'comment', 'stars']



