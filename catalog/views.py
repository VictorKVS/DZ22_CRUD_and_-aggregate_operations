from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Sum, Avg, Min, Max, Count
from .models import Product, Category
from .forms import ProductForm

# --- CRUD ОПЕРАЦИИ ---

class ProductListView(ListView):
    model = Product
    template_name = 'catalog/product_list.html'
    context_object_name = 'products'
    paginate_by = 10

    def get_queryset(self):
        queryset = Product.objects.select_related('category')
        
        # Фильтрация по категории
        category_id = self.request.GET.get('category')
        if category_id:
            queryset = queryset.filter(category_id=category_id)
            
        # Фильтрация по диапазону цен
        price_min = self.request.GET.get('price_min')
        if price_min:
            queryset = queryset.filter(price__gte=price_min)
            
        price_max = self.request.GET.get('price_max')
        if price_max:
            queryset = queryset.filter(price__lte=price_max)
            
        # Сортировка
        sort_by = self.request.GET.get('sort', '-created_at')
        valid_sorts = ['price', '-price', 'created_at', '-created_at']
        if sort_by in valid_sorts:
            queryset = queryset.order_by(sort_by)
            
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['current_sort'] = self.request.GET.get('sort', '-created_at')
        return context

class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'
    success_url = reverse_lazy('product_list')

class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'
    success_url = reverse_lazy('product_list')

class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'catalog/product_confirm_delete.html'
    success_url = reverse_lazy('product_list')

# --- АГРЕГАЦИЯ И АНАЛИТИКА (Пункты 5 и 6) ---

def analytics_view(request):
    # Общая статистика по всему каталогу
    total_products = Product.objects.count()
    total_cost = Product.objects.aggregate(total=Sum('price'))['total'] or 0
    avg_price = Product.objects.aggregate(avg=Avg('price'))['avg'] or 0
    min_price = Product.objects.aggregate(min=Min('price'))['min'] or 0
    max_price = Product.objects.aggregate(max=Max('price'))['max'] or 0

    # Статистика по категориям (количество и общая стоимость)
    categories_stats = Category.objects.annotate(
        product_count=Count('products'),
        total_category_cost=Sum('products__price'),
        avg_category_price=Avg('products__price'),
        min_category_price=Min('products__price'),
        max_category_price=Max('products__price')
    ).order_by('-total_category_cost')

    context = {
        'total_products': total_products,
        'total_cost': total_cost,
        'avg_price': avg_price,
        'min_price': min_price,
        'max_price': max_price,
        'categories_stats': categories_stats,
    }
    return render(request, 'catalog/analytics.html', context)
