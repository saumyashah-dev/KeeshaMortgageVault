
from django.contrib import admin
from .models import AccountProfile


@admin.register(AccountProfile)
class AccountProfileAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'role',
        'phone',
        'created_at',
    )

    list_filter = ('role',)

    search_fields = (
        'user__username',
        'user__email',
        'phone',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )
