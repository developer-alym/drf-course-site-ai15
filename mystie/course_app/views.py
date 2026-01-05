from .serializers import (UserProfileSerializer, CategorySerializer, CourseListSerializer, CourseDetailSerializer,
                          LessonsCreateSerializer, AssignmentSerializer, ExamSerializer, QuestionsListSerializer, QuestionsDetailSerializer, VariantsSerializer,
                          CertificateSerializer, WhoPassedTestSerializer, CourseCreateSerializer, ReviewCreateSerializers)
from .models import (UserProfile, Category, Course, Lessons, Assignment,
                     WhoPassedTest, Exam, Questions, Variants, Certificate, Review)

from rest_framework import viewsets,  generics
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .filter import CourseFilter
from .pagination import CoursePagination
from .permissions import CheckUserStatus, CheckReview, CheckCourseTeacher


class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class CourseListViewSet(generics.ListAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['course_name']
    ordering_fields = ['price', 'created_at']
    filterset_class = CourseFilter
    pagination_class = CoursePagination

class CourseDetailViewSet(generics.RetrieveAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseDetailSerializer

class CourseCreateViewSet(generics.CreateAPIView):
    serializer_class = CourseCreateSerializer
    permission_classes = [CheckUserStatus]


class CourseDeleteUpdateViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseCreateSerializer
    permission_classes = [CheckUserStatus, CheckCourseTeacher]


class LessonsViewSet(viewsets.ModelViewSet):
    queryset = Lessons.objects.all()
    serializer_class = LessonsCreateSerializer


class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializer

class WhoPassedTestViewSet(viewsets.ModelViewSet):
    queryset = WhoPassedTest.objects.all()
    serializer_class = WhoPassedTestSerializer


class ExamViewSet(viewsets.ModelViewSet):
    queryset = Exam.objects.all()
    serializer_class = ExamSerializer

class QuestionsListViewSet(generics.ListAPIView):
    queryset = Questions.objects.all()
    serializer_class = QuestionsListSerializer

class QuestionsDetailViewSet(generics.RetrieveAPIView):
    queryset = Questions.objects.all()
    serializer_class = QuestionsDetailSerializer


class VariantsViewSet(viewsets.ModelViewSet):
    queryset = Variants.objects.all()
    serializer_class = VariantsSerializer

class CertificateViewSet(viewsets.ModelViewSet):
    queryset = Certificate.objects.all()
    serializer_class = CertificateSerializer

class ReviewCreateViewSet(generics.CreateAPIView):
    serializer_class = ReviewCreateSerializers
    permission_classes = [CheckReview]
