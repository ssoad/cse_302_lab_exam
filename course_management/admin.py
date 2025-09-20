from django.contrib import admin
from course_management.models import Student, Instructor, Course, Enrollment


class EnrollmentInline(admin.TabularInline):
    model = Enrollment
    extra = 1
    autocomplete_fields = ['student']


class StudentAdmin(admin.ModelAdmin):
    search_fields = ['name']
    list_filter = ['department']
    list_display = ['name', 'email', 'department', 'enrollment_date']


class InstructorAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'department', 'hire_date', 'course_count']

    def course_count(self, obj):
        return obj.courses.count()
    course_count.short_description = 'Courses Taught'


class CourseAdmin(admin.ModelAdmin):
    list_display = [
        'course_code', 'title', 'credits', 'instructor',
        'enrolled_students_count'
    ]
    search_fields = ['course_code', 'title']
    inlines = [EnrollmentInline]

    def enrolled_students_count(self, obj):
        return obj.enrollment_set.count()
    enrolled_students_count.short_description = 'Enrolled Students'


class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'enrollment_date', 'grade']
    autocomplete_fields = ['student', 'course']


admin.site.register(Student, StudentAdmin)
admin.site.register(Instructor, InstructorAdmin)
admin.site.register(Course, CourseAdmin)
admin.site.register(Enrollment, EnrollmentAdmin)
