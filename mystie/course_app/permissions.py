from rest_framework import permissions

class CheckUserStatus(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.user.role == 'teacher':
            return True
        return False


class CheckReview(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.user.role == 'student':
            return True
        return False

class CheckCourseTeacher(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user ==  obj.teacher:
            return True
        return False
