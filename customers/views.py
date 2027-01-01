from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from .forms import CustomerForm


def register(request):
    form = CustomerForm(request.POST or None)
    if form.is_valid():
        customer = form.save(commit=False)
        customer.password = make_password(form.cleaned_data['password'])
        customer.save()
        messages.success(request, 'Registration successful')
        return redirect(request.path)
    return render(request, 'customers/register.html', {'form': form})


def login_page(request):
    return render(request, 'customers/login.html')