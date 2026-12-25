from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=150, verbose_name='Наименование', help_text="Введите наименование категории",)
    description = models.TextField(verbose_name="Описание", blank=True, null=True, help_text="Введите описание категории",)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ["name"]

class Product(models.Model):
    name = models.CharField(max_length=150, verbose_name='Наименование', help_text="Введите наименование продукта",)
    description = models.TextField(verbose_name='Описание', blank=True, null=True, help_text="Введите описание продукта")
    image = models.ImageField(upload_to='catalog/photo', blank=True, null=True, verbose_name="Изображение", help_text="Загрузите изображение продукта",)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products", verbose_name="Категория", help_text="Выберите категорию продукта", )
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Цена за покупку", help_text="Введите цену за покупку",)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата последнего изменения')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Продукт"
        verbose_name_plural = "Продукты"
        ordering = ["name"]


