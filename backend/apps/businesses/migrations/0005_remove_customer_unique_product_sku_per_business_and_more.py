from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('businesses', '0004_customer_and_more'),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[],
            state_operations=[
                migrations.RemoveConstraint(
                    model_name='customer',
                    name='unique_product_sku_per_business',
                ),
                migrations.AddConstraint(
                    model_name='product',
                    constraint=models.UniqueConstraint(
                        fields=('business', 'sku'),
                        name='unique_product_sku_per_business'
                    ),
                ),
            ],
        ),
    ]