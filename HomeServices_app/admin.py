from django.contrib import admin
from .models import *

# Register your models here.

admin.site.register(Users)
admin.site.register(Workers)
admin.site.register(Country)
admin.site.register(State)
admin.site.register(City)
admin.site.register(ServiceCategories)
admin.site.register(ServiceRequests)
admin.site.register(Response)
admin.site.register(Feedback)
admin.site.register(Profile)