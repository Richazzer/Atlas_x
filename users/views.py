from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic.edit import UpdateView
from django.urls import reverse_lazy
from .models import CustomUser, UserProfile
from .forms import CustomUserCreationForm, UserProfileUpdateForm

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            # Create associated profile
            UserProfile.objects.create(user=user)
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('users:profile')
    else:
        form = CustomUserCreationForm()
    return render(request, 'users/register.html', {'form': form})

@login_required
def profile(request):
    if request.method == 'POST':
        user_form = CustomUserCreationForm(
            request.POST, 
            request.FILES, 
            instance=request.user
        )
        profile_form = UserProfileUpdateForm(
            request.POST, 
            instance=request.user.userprofile
        )
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('users:profile')
    else:
        user_form = CustomUserCreationForm(instance=request.user)
        profile_form = UserProfileUpdateForm(instance=request.user.userprofile)

    context = {
        'user_form': user_form,
        'profile_form': profile_form
    }
    return render(request, 'users/profile.html', context)

class ProfileUpdateView(UpdateView):
    model = CustomUser
    template_name = 'users/profile_edit.html'
    fields = ['profile_picture', 'bio', 'date_of_birth', 'phone_number', 'address']
    success_url = reverse_lazy('users:profile')

    def get_object(self, queryset=None):
        return self.request.user

@login_required
def change_theme(request):
    if request.method == 'POST':
        new_theme = request.POST.get('theme')
        if new_theme in ['light', 'dark']:
            profile = request.user.userprofile
            profile.theme_preference = new_theme
            profile.save()
            messages.success(request, 'Theme updated successfully!')
    return redirect('users:profile')

@login_required
def update_notifications(request):
    if request.method == 'POST':
        profile = request.user.userprofile
        notifications = {}
        for key in request.POST:
            if key.startswith('notification_'):
                notifications[key[13:]] = True
        profile.notification_preferences = notifications
        profile.save()
        messages.success(request, 'Notification preferences updated!')
    return redirect('users:profile')
