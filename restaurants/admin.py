from django.contrib import admin
from .models import Restaurant

@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialization', 'address', 'phone', 'website')
    search_fields = ('name', 'specialization', 'address')
    list_filter = ('specialization',)
