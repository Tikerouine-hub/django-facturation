from django.shortcuts import render, redirect, get_object_or_404
from .models import Invoice, InvoiceItem
from products.models import Product


def invoice_list(request):
    invoices = Invoice.objects.all().order_by('-id')
    return render(request, 'invoices/list.html', {
        'invoices': invoices
    })


def invoice_create(request):
    products = Product.objects.all()

    if request.method == "POST":
        invoice = Invoice.objects.create()

        product_ids = request.POST.getlist('product_id')

        for product_id in product_ids:
            qty = request.POST.get(f'quantity_{product_id}')

            if qty and int(qty) > 0:
                product = Product.objects.get(id=product_id)

                InvoiceItem.objects.create(
                    invoice=invoice,
                    product=product,
                    quantity=int(qty)
                )

        return redirect('invoice_detail', pk=invoice.id)

    return render(request, 'invoices/create.html', {
        'products': products
    })


def invoice_detail(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)

    return render(request, 'invoices/detail.html', {
        'invoice': invoice
    })