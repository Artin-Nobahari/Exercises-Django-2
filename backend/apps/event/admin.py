from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.html import format_html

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
        "cover_preview",
        "title",
        "short_description",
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
        "id",
        "created_at",
        "updated_at",
    )

    exclude = ("slug",)

    fieldsets = (
        (
            _("General information"),
            {
                "fields": (
                    "title",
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

    @admin.display(description=_("Short description"))
    def short_description(self, obj):
        if obj.description:
            return obj.description[:150] + "..."
        else:
            return "-"

    @admin.display(description=_("cover"))
    def cover_preview(self, obj):
        if obj.cover:
            return format_html(
                '<img src="{}" width="80" height="60" style="object-fit:cover;border-radius:5px;" />',
                obj.image.url,
            )
        else:
            return "-"


# =========================
# Event Image Inline
# =========================


class EventImageInline(admin.TabularInline):
    model = EventImage

    extra = 1

    fields = (
        "image",
        "created_at",
        "updated_at",
    )

    readonly_fields = (
        "id",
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

    readonly_fields = (
        "id",
        "created_at",
        "updated_at",
    )

    show_change_link = True


# =========================
# Event Admin
# =========================


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "cover",
        "title",
        "short_description",
        "category",
        "venue",
        "status",
        "slug",
        "is_active",
        "created_at",
        "updated_at",
    )

    list_editable = (
        "cover",
        "title",
        "category",
        "venue",
        "status",
        "slug",
        "is_active",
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
        "category__title",
    )

    autocomplete_fields = ("category",)

    readonly_fields = (
        "id",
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
                    "cover",
                    "title",
                    "description",
                    "category",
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

    @admin.display(description=_("Short description"))
    def short_description(self, obj):
        if obj.description:
            return obj.description[:150] + "..."
        else:
            return "-"

    @admin.display(description=_("cover"))
    def cover_preview(self, obj):
        if obj.cover:
            return format_html(
                '<img src="{}" width="80" height="60" style="object-fit:cover;border-radius:5px;" />',
                obj.image.url,
            )
        else:
            return "-"


# =========================
# Ticket Type Inline
# =========================


class TicketTypeInline(admin.TabularInline):
    model = TicketType

    extra = 0

    fields = (
        "title",
        "description",
        "price",
        "discount_percent",
        "capacity",
        "sold_count",
        "sale_start",
        "sale_end",
        "is_active",
    )

    show_change_link = True


# =========================
# Event Session Admin
# =========================


@admin.register(EventSession)
class EventSessionAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "event",
        "title",
        "start_at",
        "end_at",
        "is_active",
        "ticket_types_count",
        "created_at",
        "updated_at",
    )

    list_filter = (
        "event__category",
        "is_active",
        "start_at",
        "end_at",
        "created_at",
        "updated_at",
    )

    search_fields = (
        "title",
        "event__title",
        "event__description",
        "event__slug",
    )

    autocomplete_fields = ("event",)

    readonly_fields = (
        "id",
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

    @admin.display(description=_("ticket types"))
    def ticket_types_count(self, obj):
        return obj.ticket_types.count()


# =========================
# Ticket Type Admin
# =========================


@admin.register(TicketType)
class TicketTypeAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "session",
        "title",
        "short_description",
        "price",
        "discount_percent",
        "discounted_price_display",
        "capacity",
        "sold_count",
        "remaining_capacity_display",
        "sale_start",
        "sale_end",
        "is_active",
        "created_at",
        "updated_at",
    )

    list_filter = (
        "session__event",
        "session__event__category",
        "sale_start",
        "sale_end",
        "is_active",
        "created_at",
        "updated_at",
    )

    search_fields = (
        "title",
        "session__title",
        "session__event__title",
        "session__event__description",
        "session__event__slug",
    )

    autocomplete_fields = ("session",)

    readonly_fields = (
        "id",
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

    @admin.display(description=_("Short description"))
    def short_description(self, obj):
        if obj.description:
            return obj.description[:150] + "..."
        else:
            return "-"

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
