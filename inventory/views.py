
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Category, Product, StockMovement


# Product List
def product_list(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    
    category_id = request.GET.get('category')
    low_stock = request.GET.get('low_stock')

    if category_id:
        products = products.filter(category_id=category_id)

    if low_stock:
        products = products.filter(current_stock__lte=5)

    context = {'products': products,'categories': categories,'selected_category': category_id,}
    return render(request, 'Product/product_list.html', context)

# Product Create
def product_create(request):
    categories = Category.objects.all()
    if request.method == 'POST':
        sku = request.POST.get('sku')
        name = request.POST.get('name')
        category_id = request.POST.get('category')
        unit_price = request.POST.get('unit_price')
        reorder_level = request.POST.get('reorder_level')
        if not all([sku, name, category_id, unit_price, reorder_level]):
            messages.error(request, 'All fields are required!')

        elif float(unit_price) <= 0:
            messages.error(request, 'Price must be greater than 0!')

        else:
            Product.objects.create(
                sku=sku,
                name=name,
                category_id=category_id,
                unit_price=unit_price,
                reorder_level=reorder_level
            )
            messages.success(request, 'Product added successfully!')
            return redirect('product_list')
    return render(request, 'Product/product_form.html',{'categories': categories,'page_title': 'Add Product'})

# Product Update
def product_update(request, id):
    product = get_object_or_404(Product, id=id)
    categories = Category.objects.all()
    if request.method == 'POST':
        sku = request.POST.get('sku')
        name = request.POST.get('name')
        category_id = request.POST.get('category')
        unit_price = request.POST.get('unit_price')
        reorder_level = request.POST.get('reorder_level')

        if not all([sku, name, category_id, unit_price,reorder_level]):
            messages.error(request, 'All fields are required!')

        elif float(unit_price) <= 0:
            messages.error(request, 'Price must be greater than 0!')

        else:
            product.sku = sku
            product.name = name
            product.category_id = category_id
            product.unit_price = unit_price
            product.reorder_level = reorder_level
            product.save()
            messages.success(request, 'Product updated successfully!')
            return redirect('product_list')
    return render(request, 'Product/product_form.html',{'categories': categories,'product': product,'page_title': 'Edit Product'})

# Product Delete
def product_delete(request, id):
    product = get_object_or_404(Product, id=id)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted successfully!')
        return redirect('product_list')
    return render(request, 'Product/product_confirm_delete.html',{'product': product})

# Stock IN / OUT
def stock_movement(request):
    products = Product.objects.all()
    if request.method == 'POST':
        product_id = request.POST.get('product')
        movement_type = request.POST.get('movement_type')
        quantity = int(request.POST.get('quantity'))
        reference_note = request.POST.get('reference_note')
        product = get_object_or_404(Product, id=product_id)
        if quantity <= 0:
            messages.error(request, 'Quantity must be greater than 0!')

        elif movement_type == 'OUT' and quantity > product.current_stock:
            messages.error(request, 'Insufficient Stock!')

        elif movement_type not in ['IN', 'OUT']:
            messages.error(request, 'Invalid movement type!')

        else:
            if movement_type == 'IN':
                product.current_stock += quantity
            else:
                product.current_stock -= quantity
            product.save()
            StockMovement.objects.create(
                product=product,
                movement_type=movement_type,
                quantity=quantity,
                reference_note=reference_note
            )
            messages.success(request, 'Stock updated successfully!')
            return redirect('stock_movement')
    return render(request, 'Stock/stock_form.html',{'products': products})

# Stock Movement Ledger
def movement_list(request):
    movements = StockMovement.objects.all()
    movement_type = request.GET.get('type')
    if movement_type:
        movements = movements.filter(movement_type=movement_type)
    return render(request, 'Stock/movement_list.html',{'movements': movements,'selected_type': movement_type})
