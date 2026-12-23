from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify
from django.db import models


class TimestampsModel(models.Model):
    """
    Abstract model for creation and modification timestamps.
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
    Abstract model for unique slug.
    """

    slug = models.SlugField(
        max_length=255,
        blank=True,
        unique=True,
        allow_unicode=True,
        verbose_name=_("slug"),
    )

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(
                self.title,
                allow_unicode=True,
            )

            slug = base_slug
            counter = 1

            while type(self).objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug

        super().save(*args, **kwargs)


class IsActiveModel(models.Model):
    """
    Abstract model for active status.
    """

    is_active = models.BooleanField(
        default=True,
        verbose_name=_("is active"),
    )

    class Meta:
        abstract = True


class BaseModel(TimestampsModel, SlugModel, IsActiveModel):
    """
    Base abstract model.
    """

    class Meta:
        abstract = True
