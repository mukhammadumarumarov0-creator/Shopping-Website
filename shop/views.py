from django.shortcuts import render

def dashboard(request):
    return render(request,"shop\index.html")

def shop_page(request):
    return render(request,"shop\shop.html")
