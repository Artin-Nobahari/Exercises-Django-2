from django.contrib import admin
from django.utils.translation import gettext_lazy as _

from .models import (
    Category,
    Event,
    EventImage,
    EventSession,
    TicketType,
)

# =========================
# Category Admin
# =========================


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "sub_category",
        "is_active",
        "updated_at",
        "created_at",
    )

    list_filter = (
        "sub_category",
        "is_active",
        "updated_at",
        "created_at",
    )

    list_editable = (
        "title",
        "sub_category",
        "is_active",
    )

    search_fields = (
        "title",
        "slug",
        "description",
    )

    autocomplete_fields = ("sub_category",)

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    exclude = ("slug",)

    fieldsets = (
        (
            _("General information"),
            {
                "fields": (
                    "name",
                    "description",
                    "sub_category",
                    "cover",
                )
            },
        ),
        (_("Status"), {"fields": ("is_active",)}),
        (
            _("Timestamps"),
            {
                "classes": ("collapse",),
                "fields": (
                    "created_at",
                    "updated_at",
                ),
            },
        ),
    )


# =========================
# Event Image Inline
# =========================


class EventImageInline(admin.TabularInline):
    model = EventImage

    extra = 1

    fields = (
        "image",
        "alt_text",
        "created_at",
        "updated_at",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    exclude = ("alt_text",)

    show_change_link = True


# =========================
# Event Session Inline
# =========================


class EventSessionInline(admin.TabularInline):
    model = EventSession

    extra = 0

    fields = (
        "title",
        "start_at",
        "end_at",
        "is_active",
    )

    show_change_link = True


# =========================
# Event Admin
# =========================


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "category",
        "venue",
        "status",
        "is_active",
        "created_at",
        "updated_at",
    )

    list_filter = (
        "category",
        "status",
        "is_active",
        "created_at",
        "updated_at",
    )

    search_fields = (
        "title",
        "slug",
        "description",
        "venue",
        "address",
        "category__name",
    )

    autocomplete_fields = ("category",)

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    inlines = (
        EventImageInline,
        EventSessionInline,
    )

    date_hierarchy = "created_at"

    fieldsets = (
        (
            _("Event information"),
            {
                "fields": (
                    "title",
                    "description",
                    "category",
                    "cover",
                )
            },
        ),
        (
            _("Location"),
            {
                "fields": (
                    "venue",
                    "address",
                )
            },
        ),
        (
            _("Status"),
            {
                "fields": (
                    "status",
                    "is_active",
                )
            },
        ),
        (
            _("Timestamps"),
            {
                "classes": ("collapse",),
                "fields": (
                    "created_at",
                    "updated_at",
                ),
            },
        ),
    )


# =========================
# Ticket Type Inline
# =========================


class TicketTypeInline(admin.TabularInline):
    model = TicketType

    extra = 0

    fields = (
        "title",
        "price",
        "discount_percent",
        "capacity",
        "sold_count",
        "is_active",
    )

    show_change_link = True


# =========================
# Event Session Admin
# =========================


@admin.register(EventSession)
class EventSessionAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "event",
        "start_at",
        "end_at",
        "is_active",
        "ticket_types_count",
    )

    list_display_links = ("title",)

    list_filter = (
        "is_active",
        "start_at",
        "event__category",
    )

    search_fields = (
        "title",
        "event__title",
        "event__slug",
    )

    autocomplete_fields = ("event",)

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    inlines = (TicketTypeInline,)

    date_hierarchy = "start_at"

    fieldsets = (
        (
            _("Session information"),
            {
                "fields": (
                    "event",
                    "title",
                    "start_at",
                    "end_at",
                )
            },
        ),
        (_("Status"), {"fields": ("is_active",)}),
        (
            _("Timestamps"),
            {
                "classes": ("collapse",),
                "fields": (
                    "created_at",
                    "updated_at",
                ),
            },
        ),
    )

    @admin.display(description=_("Ticket types"))
    def ticket_types_count(self, obj):
        return obj.ticket_types.count()


# =========================
# Ticket Type Admin
# =========================


@admin.register(TicketType)
class TicketTypeAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "session",
        "price",
        "discount_percent",
        "discounted_price_display",
        "capacity",
        "sold_count",
        "remaining_capacity_display",
        "is_active",
    )

    list_display_links = ("title",)

    list_filter = (
        "is_active",
        "session__event",
        "session__event__category",
        "sale_start",
    )

    search_fields = (
        "title",
        "session__title",
        "session__event__title",
    )

    autocomplete_fields = ("session",)

    readonly_fields = (
        "discounted_price_display",
        "remaining_capacity_display",
        "created_at",
        "updated_at",
    )

    date_hierarchy = "sale_start"

    fieldsets = (
        (
            _("Ticket information"),
            {
                "fields": (
                    "session",
                    "title",
                    "description",
                )
            },
        ),
        (
            _("Pricing"),
            {
                "fields": (
                    "price",
                    "discount_percent",
                    "discounted_price_display",
                )
            },
        ),
        (
            _("Capacity"),
            {
                "fields": (
                    "capacity",
                    "sold_count",
                    "remaining_capacity_display",
                )
            },
        ),
        (
            _("Sales period"),
            {
                "fields": (
                    "sale_start",
                    "sale_end",
                )
            },
        ),
        (_("Status"), {"fields": ("is_active",)}),
        (
            _("Timestamps"),
            {
                "classes": ("collapse",),
                "fields": (
                    "created_at",
                    "updated_at",
                ),
            },
        ),
    )

    @admin.display(description=_("Discounted price"))
    def discounted_price_display(self, obj):
        if obj.pk:
            return obj.discounted_price

        return "-"

    @admin.display(description=_("Remaining capacity"))
    def remaining_capacity_display(self, obj):
        if obj.pk:
            return obj.remaining_capacity

        return "-"
