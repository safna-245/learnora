from rest_framework.permissions import BasePermission

class IsLessonOwner(BasePermission):

    def has_object_permission(self, request, view, obj):
        return obj.module.course.trainer == request.user