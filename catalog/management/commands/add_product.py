from django.core.management.base import BaseCommand
from catalog.models import Category, Product

class Command(BaseCommand):
    help = 'Add test product to the database'

    def handle(self, *args, **kwargs):
        Product.objects.all().delete()
        Category.objects.all().delete()

        category, created = Category.objects.get_or_create(name='молочная продукция', defaults={'description':'молочная продукция с коротким сроком годности'}, )
        if created:
            self.stdout.write(self.style.SUCCESS("Category created"))

        products = [
            {'name': 'кефир', 'price': 80.00, 'category': category, 'description': 'простоквашино'},
            {'name': 'ряженка', 'price': 70.00, 'category': category, 'description': 'домик в деревне' },
        ]

        for product_data in products:
            product, created = Product.objects.get_or_create(name=product_data["name"], defaults=product_data,)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully added product: {product.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'Product already exists: {product.name}'))

