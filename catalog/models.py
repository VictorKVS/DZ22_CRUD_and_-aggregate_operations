"""
FILE: models.py
PATH: catalog/models.py
PURPOSE: Модели для каталога товаров с валидацией и связями.
"""
from django.db import models
from django.core.validators import MinValueValidator
from django.utils.translation import gettext_lazy as _


class Category(models.Model):
    """Модель категории товара"""
    name = models.CharField(_('Название категории'), max_length=100, unique=True)

    class Meta:
        verbose_name = _('Категория')
        verbose_name_plural = _('Категории')
        ordering = ['name']

    def __str__(self):
        return self.name


class Product(models.Model):
    """
    Модель товара.
    Включает валидацию цены (>= 0) и авто-поля для дат.
    """
    name = models.CharField(_('Название товара'), max_length=200)
    price = models.DecimalField(
        _('Цена'), 
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(0, message="Цена не может быть отрицательной")]
    )
    description = models.TextField(_('Описание товара'), blank=True)
    category = models.ForeignKey(
        Category, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='products',
        verbose_name=_('Категория')
    )
    created_at = models.DateTimeField(_('Дата добавления'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Дата обновления'), auto_now=True)

    class Meta:
        verbose_name = _('Товар')
        verbose_name_plural = _('Товары')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['price']),
            models.Index(fields=['category']),
        ]

    def __str__(self):
        return f"{self.name} ({self.price} ₽)"
