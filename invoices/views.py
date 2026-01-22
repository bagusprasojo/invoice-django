from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
import json

from .forms import (
    BusinessProfileForm,
    CustomerForm,
    InvoiceForm,
    InvoiceItemFormSet,
    ProductForm,
)
from .models import BusinessProfile, Customer, Invoice, Product
from .pdf import build_invoice_pdf


@login_required
def dashboard(request):
    invoices = Invoice.objects.select_related('customer').order_by('-issue_date', '-id')
    return render(request, 'invoices/dashboard.html', {'invoices': invoices})


@login_required
def customer_list(request):
    customers = Customer.objects.order_by('name')
    return render(request, 'invoices/customer_list.html', {'customers': customers})


@login_required
def customer_create(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Pelanggan berhasil disimpan.')
            return redirect('customer_list')
    else:
        form = CustomerForm()
    return render(request, 'invoices/customer_form.html', {'form': form, 'title': 'Tambah Pelanggan'})


@login_required
def customer_update(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, 'Pelanggan berhasil diperbarui.')
            return redirect('customer_list')
    else:
        form = CustomerForm(instance=customer)
    return render(request, 'invoices/customer_form.html', {'form': form, 'title': 'Edit Pelanggan'})


@login_required
def product_list(request):
    products = Product.objects.order_by('name')
    return render(request, 'invoices/product_list.html', {'products': products})


@login_required
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produk berhasil disimpan.')
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'invoices/product_form.html', {'form': form, 'title': 'Tambah Produk'})


@login_required
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produk berhasil diperbarui.')
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'invoices/product_form.html', {'form': form, 'title': 'Edit Produk'})


@login_required
def invoice_create(request):
    if request.method == 'POST':
        form = InvoiceForm(request.POST)
        formset = InvoiceItemFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            invoice = form.save()
            formset.instance = invoice
            formset.save()
            messages.success(request, 'Invoice berhasil dibuat.')
            return redirect('invoice_detail', pk=invoice.pk)
    else:
        form = InvoiceForm(initial={'issue_date': timezone.localdate()})
        formset = InvoiceItemFormSet()
    products = list(Product.objects.all())
    product_prices = {str(product.id): float(product.price) for product in products}
    return render(
        request,
        'invoices/invoice_form.html',
        {
            'form': form,
            'formset': formset,
            'title': 'Buat Invoice',
            'product_prices_json': json.dumps(product_prices),
            'products': products,
        },
    )


@login_required
def invoice_update(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    if request.method == 'POST':
        form = InvoiceForm(request.POST, instance=invoice)
        formset = InvoiceItemFormSet(request.POST, instance=invoice)
        if form.is_valid() and formset.is_valid():
            invoice = form.save()
            formset.save()
            messages.success(request, 'Invoice berhasil diperbarui.')
            return redirect('invoice_detail', pk=invoice.pk)
    else:
        form = InvoiceForm(instance=invoice)
        formset = InvoiceItemFormSet(instance=invoice)
    products = list(Product.objects.all())
    product_prices = {str(product.id): float(product.price) for product in products}
    return render(
        request,
        'invoices/invoice_form.html',
        {
            'form': form,
            'formset': formset,
            'title': 'Edit Invoice',
            'product_prices_json': json.dumps(product_prices),
            'products': products,
        },
    )


@login_required
def invoice_detail(request, pk):
    invoice = get_object_or_404(Invoice.objects.select_related('customer'), pk=pk)
    return render(request, 'invoices/invoice_detail.html', {'invoice': invoice})


@login_required
def invoice_pdf(request, pk):
    invoice = get_object_or_404(Invoice.objects.prefetch_related('items__product'), pk=pk)
    business_profile = BusinessProfile.objects.first()
    paper = request.GET.get('paper', '80')
    if paper not in {'58', '80'}:
        raise Http404()
    buffer = build_invoice_pdf(invoice, business_profile, paper=paper)
    filename = f"{invoice.number}.pdf"
    return FileResponse(buffer, as_attachment=True, filename=filename)


@login_required
def business_profile_edit(request):
    profile = BusinessProfile.objects.first()
    if request.method == 'POST':
        form = BusinessProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profil usaha berhasil disimpan.')
            return redirect('business_profile')
    else:
        form = BusinessProfileForm(instance=profile)
    return render(request, 'invoices/business_profile_form.html', {'form': form, 'title': 'Profil Usaha'})


def offline(request):
    return render(request, 'offline.html')
