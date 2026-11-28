
import os
import sys
import random
from pathlib import Path
from datetime import timedelta
from decimal import Decimal

from faker import Faker

# Project configuration
BASE_DIR = Path(__file__).resolve().parents[2]
BACKEND_DIR = BASE_DIR / "backend"

sys.path.insert(0, str(BACKEND_DIR))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django
django.setup()

from django.utils import timezone
from apps.businesses.models import (
    Business, Product, Customer, Order, OrderItem
)

fake = Faker("en_IN")
random.seed(42)


def generate_products(business):
    print("Generating products...")

    products = []

    product_names = [
        "Wireless Mouse", "Mechanical Keyboard", "Monitor",
        "Laptop Stand", "USB Hub", "Webcam", "Headphones",
        "Bluetooth Speaker", "External Hard Drive", "SSD",
        "Printer", "Router", "Power Bank", "Smart Watch",
        "Tablet", "Mobile Phone", "Keyboard Cover",
        "Laptop Bag", "Charging Cable", "Phone Case",
        "Microphone", "Gaming Mouse", "Desk Lamp",
        "Memory Card", "Graphics Tablet", "USB Drive",
        "Cooling Pad", "WiFi Adapter", "Computer Chair"
    ]

    for index, name in enumerate(product_names, start=1):
        cost = Decimal(random.randint(500, 30000))
        selling = cost + Decimal(random.randint(200, 10000))

        products.append(
            Product.objects.create(
                business=business,
                name=name,
                sku=f"DEMO-{index:03d}",
                category="Electronics",
                description=f"Demo product: {name}",
                selling_price=selling,
                cost_price=cost,
                stock_quantity=random.randint(10, 200)
            )
        )

    print(f"{len(products)} demo products created.")
    return products


def generate_customers(business):
    print("Generating customers...")

    customers = []

    for index in range(1, 501):
        customers.append(
            Customer.objects.create(
                business=business,
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                email=f"bizpulse.demo.{index}@example.com",
                phone=fake.phone_number()[:20],
                company_name=fake.company(),
                address=fake.address()
            )
        )

    print(f"{len(customers)} customers created.")
    return customers


def generate_orders(business, customers, products):
    print("Generating 5,000 orders...")

    orders = []
    now = timezone.now()

    for index in range(1, 5001):
        order_status = random.choices(
            ["delivered", "confirmed", "processing",
             "shipped", "pending", "cancelled"],
            weights=[75, 5, 8, 7, 3, 2]
        )[0]

        payment_status = (
            "paid" if order_status in
            ["delivered", "shipped", "processing", "confirmed"]
            else "pending" if order_status == "pending"
            else random.choice(["failed", "refunded"])
        )

        orders.append(
            Order(
                business=business,
                customer=random.choice(customers),
                order_number=f"DEMO-{index:05d}",
                order_date=now - timedelta(
                    days=random.randint(0, 365)
                ),
                order_status=order_status,
                payment_status=payment_status
            )
        )

    Order.objects.bulk_create(orders, batch_size=500)

    print("Creating order items...")

    order_items = []

    for order in orders:
        for _ in range(random.randint(1, 3)):
            product = random.choice(products)

            order_items.append(
                OrderItem(
                    order=order,
                    product=product,
                    quantity=random.randint(1, 5),
                    unit_price=product.selling_price,
                    unit_cost=product.cost_price
                )
            )

    OrderItem.objects.bulk_create(order_items, batch_size=1000)

    print(f"{len(orders)} orders created.")
    print(f"{len(order_items)} order items created.")


def main():
    print("\nStarting BizPulse dataset generation...\n")

    business = Business.objects.get(id=1)

    # Remove only data created by this demo generator.
    Order.objects.filter(
        business=business,
        order_number__startswith="DEMO-"
    ).delete()

    Customer.objects.filter(
        business=business,
        email__startswith="bizpulse.demo."
    ).delete()

    Product.objects.filter(
        business=business,
        sku__startswith="DEMO-"
    ).delete()

    products = generate_products(business)
    customers = generate_customers(business)

    generate_orders(business, customers, products)

    print("\nDataset generation completed successfully!")


if __name__ == "__main__":
    main()
