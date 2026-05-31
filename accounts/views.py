from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from .models import User
from .forms import UserCreateForm, UserUpdateForm


def user_list(request):
    """Display all users."""
    users_qs = User.objects.all()
    per_page_options = [2, 10, 30]
    per_page_raw = request.GET.get('per_page', '10')
    try:
        per_page = int(per_page_raw)
    except (TypeError, ValueError):
        per_page = 10
    if per_page not in per_page_options:
        per_page = 10

    paginator = Paginator(users_qs, per_page)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    query_params = request.GET.copy()
    query_params.pop('page', None)
    query_params['per_page'] = str(per_page)
    base_query = query_params.urlencode()

    return render(request, 'accounts/user_list.html', {
        'users': page_obj,
        'page_obj': page_obj,
        'per_page': per_page,
        'per_page_options': per_page_options,
        'base_query': base_query,
    })


def user_detail(request, pk):
    """Display a single user's profile."""
    user = get_object_or_404(User, pk=pk)
    return render(request, 'accounts/user_detail.html', {'user': user})


def user_create(request):
    """Create a new user."""
    if request.method == 'POST':
        form = UserCreateForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'User "{user.name}" created successfully.')
            return redirect('accounts:user_detail', pk=user.pk)
    else:
        form = UserCreateForm()

    return render(request, 'accounts/user_form.html', {
        'form': form,
        'page_title': 'Create User',
        'submit_label': 'Create',
    })


def user_update(request, pk):
    """Update an existing user."""
    user = get_object_or_404(User, pk=pk)

    if request.method == 'POST':
        form = UserUpdateForm(request.POST, request.FILES, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, f'User "{user.name}" updated successfully.')
            return redirect('accounts:user_detail', pk=user.pk)
    else:
        form = UserUpdateForm(instance=user)

    return render(request, 'accounts/user_form.html', {
        'form': form,
        'page_title': 'Update User',
        'submit_label': 'Save Changes',
        'user': user,
    })


def user_delete(request, pk):
    """Delete a user after confirmation."""
    user = get_object_or_404(User, pk=pk)

    if request.method == 'POST':
        name = user.name
        user.delete()
        messages.success(request, f'User "{name}" deleted successfully.')
        return redirect('accounts:user_list')

    return render(request, 'accounts/user_confirm_delete.html', {'user': user})
