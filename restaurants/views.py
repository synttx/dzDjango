from django.shortcuts import render, get_object_or_404, redirect
from .models import Restaurant
from .forms import RestaurantForm

def restaurant_list(request):
    query = request.GET.get('specialization', '').strip()
    if query:
        restaurants = Restaurant.objects.filter(specialization__icontains=query)
    else:
        restaurants = Restaurant.objects.all()
    
    context = {
        'restaurants': restaurants,
        'query': query,
    }
    return render(request, 'restaurants/list.html', context)

def restaurant_add(request):
    if request.method == 'POST':
        form = RestaurantForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('restaurant_list')
    else:
        form = RestaurantForm()
    
    context = {
        'form': form,
        'title': 'Додати новий ресторан',
        'is_edit': False
    }
    return render(request, 'restaurants/form.html', context)

def restaurant_edit(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    if request.method == 'POST':
        form = RestaurantForm(request.POST, instance=restaurant)
        if form.is_valid():
            form.save()
            return redirect('restaurant_list')
    else:
        form = RestaurantForm(instance=restaurant)
    
    context = {
        'form': form,
        'restaurant': restaurant,
        'title': f'Редагувати: {restaurant.name}',
        'is_edit': True
    }
    return render(request, 'restaurants/form.html', context)

def restaurant_delete(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    if request.method == 'POST':
        restaurant.delete()
        return redirect('restaurant_list')
    
    context = {
        'restaurant': restaurant
    }
    return render(request, 'restaurants/confirm_delete.html', context)
