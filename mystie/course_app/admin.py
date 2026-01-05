from django.contrib import admin
from .models import (UserProfile, Category, Course, Lessons, Assignment,
                     WhoPassedTest, Exam, Questions, Variants, Certificate, Review)


class VariantInline(admin.TabularInline):
    model = Variants
    extra = 1

class QuestionAdmin(admin.ModelAdmin):
    inlines = [VariantInline]

admin.site.register(UserProfile)
admin.site.register(Category)
admin.site.register(Course)
admin.site.register(Lessons)
admin.site.register(Assignment)
admin.site.register(WhoPassedTest)
admin.site.register(Exam)
admin.site.register(Questions, QuestionAdmin)
admin.site.register(Certificate)
admin.site.register(Review)




