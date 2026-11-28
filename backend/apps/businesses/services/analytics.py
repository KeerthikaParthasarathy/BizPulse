from decimal import Decimal

from django.db.models import Sum, F, DecimalField, ExpressionWrapper

from apps.businesses.models import Order, OrderItem


def get_sales_overview(business_id, start_date=None, end_date=None):

    # 1. Get completed orders for the selected business
    orders = Order.objects.filter(
        business_id=business_id,
        order_status='delivered'
    )

    # 2. Apply date filters
    if start_date:
        orders = orders.filter(order_date__date__gte=start_date)

    if end_date:
        orders = orders.filter(order_date__date__lte=end_date)

    # 3. Count completed orders
    total_orders = orders.count()

    # 4. Get all order items belonging to these orders
    order_items = OrderItem.objects.filter(order__in=orders)

    # 5. Calculate total revenue
    revenue_result = order_items.aggregate(
        total=Sum(
            ExpressionWrapper(
                F('quantity') * F('unit_price'),
                output_field=DecimalField(max_digits=20, decimal_places=2)
            )
        )
    )

    total_revenue = revenue_result['total'] or Decimal('0.00')

    # 6. Calculate total cost
    cost_result = order_items.aggregate(
        total=Sum(
            ExpressionWrapper(
                F('quantity') * F('unit_cost'),
                output_field=DecimalField(max_digits=20, decimal_places=2)
            )
        )
    )

    total_cost = cost_result['total'] or Decimal('0.00')

    # 7. Calculate gross profit
    gross_profit = total_revenue - total_cost

    # 8. Calculate profit margin
    if total_revenue > 0:
        profit_margin = (gross_profit / total_revenue) * 100
    else:
        profit_margin = Decimal('0.00')

    # 9. Calculate average order value
    if total_orders > 0:
        average_order_value = total_revenue / total_orders
    else:
        average_order_value = Decimal('0.00')

    # 10. Return analytics
    return {
        'total_revenue': total_revenue,
        'total_cost': total_cost,
        'gross_profit': gross_profit,
        'profit_margin': round(profit_margin, 2),
        'total_orders': total_orders,
        'average_order_value': round(average_order_value, 2),
    }