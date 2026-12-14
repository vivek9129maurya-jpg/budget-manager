import random
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from .models import Transaction
from .forms import TransactionForm, CustomSignupForm

def signup_view(request):
    if request.method == 'POST':
        form = CustomSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = CustomSignupForm()
    return render(request, 'tracker/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'tracker/login.html', {'form': form})

def send_otp_view(request):
    error = None
    if request.method == 'POST':
        email = request.POST.get('email')
        user = User.objects.filter(email=email).first()
        
        if user:
            otp = str(random.randint(100000, 999999))
            request.session['otp'] = otp
            request.session['otp_email'] = email

            send_mail(
                subject='Budget Manager Login OTP',
                message=f'Aapka login OTP hai: {otp}',
                from_email='noreply@budgetmanager.com',
                recipient_list=[email],
            )
            return redirect('verify_otp')
        else:
            error = "Ye Email registered nahi hai! Pehle Signup karein."

    return render(request, 'tracker/email_login.html', {'error': error})

def verify_otp_view(request):
    error = None
    if request.method == 'POST':
        entered_otp = request.POST.get('otp')
        saved_otp = request.session.get('otp')
        email = request.session.get('otp_email')

        if entered_otp == saved_otp and email:
            user = User.objects.filter(email=email).first()
            login(request, user)
            del request.session['otp']
            return redirect('dashboard')
        else:
            error = "Galat OTP! Dobara check karein."

    return render(request, 'tracker/verify_otp.html', {'error': error})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.user = request.user
            transaction.save()
            return redirect('dashboard')
    else:
        form = TransactionForm()

    transactions = Transaction.objects.filter(user=request.user).order_by('-date')
    total_income = sum(t.amount for t in transactions if t.transaction_type == 'Income')
    total_expense = sum(t.amount for t in transactions if t.transaction_type == 'Expense')
    balance = total_income - total_expense

    return render(request, 'tracker/dashboard.html', {
        'form': form,
        'transactions': transactions,
        'total_income': total_income,
        'total_expense': total_expense,
        'balance': balance,
    })

@login_required
def delete_transaction(request, id):
    transaction = get_object_or_404(Transaction, id=id, user=request.user)
    transaction.delete()
    return redirect('dashboard')
