from django.shortcuts import render

# Create your views here.
from products.models import Product
from orders.models import Order
from shipments.models import Shipment
from django.db.models import Count
from django.contrib.auth.decorators import login_required
@login_required
def dashboard_home(request):
    product_count = Product.objects.count()
    order_count = Order.objects.count()
    shipment_count = Shipment.objects.count()

    # orders by status for pie chart
    order_status_qs = Order.objects.values('status').annotate(total=Count('status'))
    order_status_labels = [item['status'] for item in order_status_qs]
    order_status_data = [item['total'] for item in order_status_qs]

    #product by category
    product_category_qs = Product.objects.values('category').annotate(total=Count('category'))
    product_category_labels = [item['category'] for item in product_category_qs]
    product_category_data = [item['total'] for item in product_category_qs]

    context = {
        'product_count': product_count,
        'order_count': order_count,
        'shipment_count':shipment_count,
        'order_status_labels':order_status_labels,
        'order_status_data':order_status_data,
        'product_category_labels':product_category_labels,
        'product_category_data':product_category_data
    }
    return render(request,'dashboard/home.html',context)