from django.urls import path, include
from rest_framework import routers
from .views import (UserProfileViewSet, CategoryViewSet, CourseListViewSet, CourseDetailViewSet, LessonsViewSet,
                    AssignmentViewSet, WhoPassedTestViewSet, ExamViewSet, QuestionsListViewSet, QuestionsDetailViewSet, VariantsViewSet,
                    CertificateViewSet, CourseCreateViewSet, CourseDeleteUpdateViewSet, ReviewCreateViewSet)

router = routers.SimpleRouter()
router.register(r'user_profile', UserProfileViewSet, basename='user-profile')
router.register(r'category', CategoryViewSet, basename='category')
router.register(r'lesson', LessonsViewSet, basename='lesson')
router.register(r'exam', ExamViewSet, basename='exam')
router.register(r'assignment', AssignmentViewSet, basename='assignment')
router.register(r'who_passed', WhoPassedTestViewSet, basename='who-passed')
router.register(r'variants', VariantsViewSet, basename='variants')
router.register(r'certificate', CertificateViewSet, basename='certificate')


urlpatterns = [
    path('', include(router.urls)),

    path('course/', CourseListViewSet.as_view(), name='course-list'),
    path('course/<int:pk>/', CourseDetailViewSet.as_view(), name='course-detail'),
    path('course_create/', CourseCreateViewSet.as_view(), name='course-create'),
    path('course_update/<int:pk>/', CourseDeleteUpdateViewSet.as_view(), name='course-update-delete'),

    path('question/', QuestionsListViewSet.as_view(), name='question-list'),
    path('question/<int:pk>/', QuestionsDetailViewSet.as_view(), name='question-detail'),

    path('review_create/', ReviewCreateViewSet.as_view(), name='review-create')
    
]