from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from .models import Product
from django.contrib import messages
from django.db.models.deletion import ProtectedError



def product_list(request):
    products = Product.objects.all().order_by('-id')

    paginator = Paginator(products, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'products/list.html', {
        'products': page_obj
    })



def product_create(request):
    if request.method == "POST":
        Product.objects.create(
            name=request.POST['name'],
            price=request.POST['price'],
            expiry_date=request.POST['expiry_date']
        )
        return redirect('product_list')

    return render(request, 'products/form.html')



def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == "POST":
        product.name = request.POST['name']
        product.price = request.POST['price']

        expiry_date = request.POST.get('expiry_date')
        if expiry_date:
            product.expiry_date = expiry_date

        product.save()
        return redirect('product_list')

    return render(request, 'products/form.html', {
        'product': product
    })

def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    return redirect('product_list')