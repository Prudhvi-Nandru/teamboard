from django.contrib import admin

from .models import Company
from .models import KBEntry
from .models import QueryLog


admin.site.register(Company)
admin.site.register(KBEntry)
admin.site.register(QueryLog)