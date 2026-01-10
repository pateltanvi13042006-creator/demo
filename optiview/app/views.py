from django.shortcuts import render


def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')
def contact(request):
    return render(request,'contact.html')
def shop(request):
    return render(request, 'shop.html')


products = [
    {
        'id': 1,
        'name': 'Sport Goggles',
        'price': 1499,
        'image': 'images/product1.jpg',
        'description': 'Perfect for outdoor sports and riding.',
        'category': 'Men',
        'subcategory': 'Sport'
    },
    {
        'id': 2,
        'name': 'Classic Goggles',
        'price': 1299,
        'image': 'images/product2.jpg',
        'description': 'Stylish classic goggles for daily use.',
        'category': 'Women',
        'subcategory': 'Classic'
    }
]

def shop(request):
    return render(request, 'shop.html', {'products': products})


def product_detail(request, id):
    product = next(p for p in products if p['id'] == id)
    return render(request, 'product_detail.html', {'product': product})

