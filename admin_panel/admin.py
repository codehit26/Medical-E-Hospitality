from django.contrib import admin
from .models import Facility, Department, Resource, UserProfile

admin.site.register(Facility)
admin.site.register(Department)
admin.site.register(Resource)
admin.site.register(UserProfile)