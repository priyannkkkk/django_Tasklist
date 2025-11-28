from django.contrib import admin
from .models import OTPRecord

@admin.register(OTPRecord)
class OTPRecordAdmin(admin.ModelAdmin):
    list_display = ("id", "is_used", "created_at", "expires_at")
    readonly_fields = ("encrypted_hex", "created_at", "expires_at")
    search_fields = ("id",)
