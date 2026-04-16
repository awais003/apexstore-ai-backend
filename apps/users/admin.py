from django import forms
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, UserRole

class UserCreationForm(forms.ModelForm):
    """Custom form for creating users in the Admin panel."""
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ('email', 'role')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user

class UserChangeForm(forms.ModelForm):
    """Custom form for updating users in the Admin panel."""
    class Meta:
        model = User
        fields = ('email', 'role', 'is_active')


@admin.register(User)
class CustomUserAdmin(BaseUserAdmin):
    # Use our custom forms
    form = UserChangeForm
    add_form = UserCreationForm

    # Columns to show in the User List view
    list_display = ('uid', 'email', 'role', 'is_active', 'is_deleted', 'date_joined')
    list_filter = ('role', 'is_active', 'is_deleted')
    
    # Define how fields are grouped in the Edit page
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Permissions & Roles', {'fields': ('role', 'is_active', 'is_deleted')}),
        ('Important Dates', {'fields': ('last_login', 'date_joined')}),
    )

    # Define how fields appear in the "Add User" page
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'role', 'password', 'is_active'),
        }),
    )

    search_fields = ('email',)
    ordering = ('-date_joined',)
    filter_horizontal = ()
    
    # Prevent manual editing of auto-generated timestamps
    readonly_fields = ('uid', 'last_login', 'date_joined')

    def get_queryset(self, request):
        """
        Industrial Standard: Ensure the Admin can see deleted users 
        so they can be restored if needed.
        """
        return self.model.all_objects.all()
