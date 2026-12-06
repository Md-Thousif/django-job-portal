from django.contrib import admin
from .models import job,application


class jobadmin(admin.ModelAdmin):
    list_display=['title','company','salary',
            'description',
            'location',
            'posted_by','date_posted']
    list_filter=['location','date_posted']
    search_fields=['title','company']

class applicationadmin(admin.ModelAdmin):
    list_display=['applicant','job','date_applied']

admin.site.register(job,jobadmin)
admin.site.register(application,applicationadmin)