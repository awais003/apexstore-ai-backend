from django.contrib import admin
from .models import ActivityLog, AILog

@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = ('created_at', 'user', 'action', 'model_name')
    readonly_fields = ('user', 'action', 'model_name', 'object_id', 'changes', 'ip_address', 'created_at')
    list_filter = ('model_name', 'created_at')

@admin.register(AILog)
class AILogAdmin(admin.ModelAdmin):
    list_display = ('agent_name', 'tokens_used', 'latency_ms', 'created_at')
    readonly_fields = ('agent_name', 'prompt_text', 'ai_response', 'tokens_used', 'latency_ms', 'metadata', 'created_at')
    list_filter = ('agent_name',)
