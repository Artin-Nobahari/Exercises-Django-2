from django.db import models
from django.utils.translation import gettext_lazy as _

# Create your models here.


class DateTimeModel(models.Model):
    """
    The DateTimeModel class for adding `created_at` and `updated_at` fields.
    """

    created_at = models.DateTimeField(
        auto_now_add=True,
        editable=False,
        verbose_name=_("created at"),
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        editable=False,
        verbose_name=_("updated at"),
    )

    class Meta:
        abstract = True


class SlugModel(models.Model):
    """
    The SlugModel class for adding `slug` field.
    """

    slug = models.SlugField(
        max_length=255,
        blank=True,
        unique=True,
        editable=True,
        allow_unicode=True,
        verbose_name=_("slug"),
    )

    class Meta:
        abstract = True


class IsActiveModel(models.Model):
    """
    The IsActiveModel class for adding `created_at`, `updated_at`, `slug` and `is_active` field.
    """

    is_active = models.BooleanField(
        default=True,
        editable=True,
        verbose_name=_("is active"),
    )

    class Meta:
        abstract = True


class BaseModel(DateTimeModel, SlugModel, IsActiveModel):
    """
    The BaseModel class for adding `is_active` field.
    """

    class Meta:
        abstract = True
