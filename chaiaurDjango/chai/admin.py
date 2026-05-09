from django.contrib import admin
from .models import ChaiVarity, ChaiReview, Store, ChaiCertificate


class ChaiReviewInline(admin.TabularInline):
    model = ChaiReview
    extra = 2


@admin.register(ChaiVarity)
class ChaiVarityAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'date_added')
    inlines = [ChaiReviewInline]


@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ('name', 'location')
    filter_horizontal = ('chai_varities',)


@admin.register(ChaiCertificate)
class ChaiCertificateAdmin(admin.ModelAdmin):
    list_display = ('chai', 'certificate_number')



