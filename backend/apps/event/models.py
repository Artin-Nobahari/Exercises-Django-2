from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import (
    MinValueValidator,
    MaxValueValidator,
)
from django.core.exceptions import ValidationError


from apps.core.models import (
    BaseModel,
    TimestampsModel,
    IsActiveModel,
)


class Category(BaseModel):
    """
    Event category model.
    """

    title = models.CharField(
        max_length=255,
        unique=True,
        verbose_name=_("title"),
    )

    description = models.TextField(
        blank=True,
        verbose_name=_("description"),
    )

    sub_category = models.ForeignKey(
        blank=True,
        to="self",
        on_delete=models.CASCADE,
        related_name="sub_categories",
        verbose_name=_("sub category"),
    )

    cover = models.ImageField(
        upload_to="categories/covers/",
        blank=True,
        verbose_name=_("cover"),
    )

    class Meta:
        verbose_name = _("category")
        verbose_name_plural = _("categories")
        ordering = ("title",)

    def __str__(self):
        return self.title


class Event(BaseModel):
    """
    Main event model.
    """

    title = models.CharField(
        max_length=255,
        verbose_name=_("title"),
    )

    description = models.TextField(
        verbose_name=_("description"),
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="events",
        verbose_name=_("category"),
    )

    venue = models.CharField(
        max_length=255,
        verbose_name=_("venue"),
    )

    address = models.TextField(
        blank=True,
        verbose_name=_("address"),
    )

    cover = models.ImageField(
        upload_to="events/covers/",
        verbose_name=_("cover"),
    )

    class Status(models.TextChoices):
        DRAFT = "draft", _("draft")
        PUBLISHED = "published", _("published")
        CANCELLED = "cancelled", _("cancelled")
        COMPLETED = "completed", _("completed")

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT,
        verbose_name=_("status"),
    )

    class Meta:
        verbose_name = _("event")
        verbose_name_plural = _("events")
        ordering = ("-created_at",)

    def __str__(self):
        return self.title


class EventImage(TimestampsModel):
    """
    Additional images for an event.
    """

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name=_("event"),
    )

    image = models.ImageField(
        upload_to="events/images/",
        verbose_name=_("image"),
    )

    alt_text = models.CharField(
        max_length=255,
        blank=True,
        verbose_name=_("alternative text"),
    )

    class Meta:
        verbose_name = _("event image")
        verbose_name_plural = _("event images")

    def __str__(self):
        return f"{self.event.title} - {self.pk}"

    def save(self, *args, **kwargs):
        if not self.alt_text:
            self.alt_text = self.event.title

        super().save(*args, **kwargs)


class EventSession(TimestampsModel, IsActiveModel):
    """
    Event session model.
    """

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="sessions",
        verbose_name=_("event"),
    )

    title = models.CharField(
        max_length=255,
        verbose_name=_("title"),
    )

    start_at = models.DateTimeField(
        verbose_name=_("start at"),
    )

    end_at = models.DateTimeField(
        verbose_name=_("end at"),
    )

    class Meta:
        verbose_name = _("event session")
        verbose_name_plural = _("event sessions")
        ordering = ("start_at",)

        constraints = [
            models.CheckConstraint(
                condition=models.Q(end_at__gt=models.F("start_at")),
                name="session_end_after_start",
            ),
        ]

    def __str__(self):
        return f"{self.event.title} - {self.title}"

    def clean(self):
        super().clean()

        if self.start_at and self.end_at and self.end_at <= self.start_at:

            raise ValidationError({"end_at": _("End time must be after start time.")})


class TicketType(TimestampsModel, IsActiveModel):
    """
    Ticket type model.
    """

    session = models.ForeignKey(
        EventSession,
        on_delete=models.PROTECT,
        related_name="ticket_types",
        verbose_name=_("session"),
    )

    title = models.CharField(
        max_length=255,
        verbose_name=_("title"),
    )

    description = models.TextField(
        blank=True,
        verbose_name=_("description"),
    )

    price = models.DecimalField(
        default=0,
        max_digits=9,
        decimal_places=0,
        verbose_name=_("price"),
    )

    discount_percent = models.PositiveSmallIntegerField(
        default=0,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100),
        ],
        verbose_name=_("discount percent"),
    )

    capacity = models.PositiveIntegerField(
        validators=[MinValueValidator(1)],
        verbose_name=_("capacity"),
    )

    sold_count = models.PositiveIntegerField(
        default=0,
        verbose_name=_("sold count"),
    )

    sale_start = models.DateTimeField(
        verbose_name=_("sale start"),
    )

    sale_end = models.DateTimeField(
        verbose_name=_("sale end"),
    )

    class Meta:
        verbose_name = _("ticket type")
        verbose_name_plural = _("ticket types")
        ordering = ("price",)

        constraints = [
            models.CheckConstraint(
                condition=models.Q(sold_count__lte=models.F("capacity")),
                name="ticket_sold_not_over_capacity",
            ),
            models.CheckConstraint(
                condition=models.Q(sale_end__gt=models.F("sale_start")),
                name="ticket_sale_end_after_start",
            ),
        ]

    def __str__(self):
        return f"{self.session.event.title} - {self.title}"

    @property
    def discounted_price(self):
        return self.price * (100 - self.discount_percent) / 100

    @property
    def remaining_capacity(self):
        return self.capacity - self.sold_count

    def clean(self):
        super().clean()

        if self.sold_count > self.capacity:
            raise ValidationError(
                {"capacity": _("Capacity cannot be less than sold tickets.")}
            )

        if self.sale_start and self.sale_end and self.sale_end <= self.sale_start:
            raise ValidationError({"sale_end": _("Sale end must be after sale start.")})
