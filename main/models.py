from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название продукта")
    description = models.TextField(verbose_name="Описание продукта")
    category = models.CharField(max_length=255, verbose_name="Категория товара")
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Цена")
    delivery = models.BooleanField(default=False, verbose_name="Доставка")
    

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "Продукт"
        verbose_name_plural = "Продукты"

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='product_images/', verbose_name='Фото')

    def __str__(self):
        return f"Изображение для {self.product.title}"
