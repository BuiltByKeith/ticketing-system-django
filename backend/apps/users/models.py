# Create User your models here.
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
# AbstractBaseUser = bare-bonus user model - gives you password hashing + last_login only
# You define ALL other fields yourself
# BaseUserManager = base class for writing your own user creation logic
# PermissionsMixin = adds is_superuser, groups, user_permissions (needed for Django admin)

from core.models import TimeStampedModel

class UserManager(BaseUserManager):
    '''
    Custom manager that controls how users are created. 
    = Like laravel's UserFactory or the create(0 logic in AuthController)
    Required when using AbstractBaseUser
    '''
    
    def create_user(self, email, password=None, **extra_fields):
        '''
        Creates a regular user.
        = Like User::create() in Laravel
        '''

        if not email:
            raise ValueError("Email address is required")
        
        email = self.normalize_email(email)
        # normalize_email lowercases the domain part e.g. User@GMAIL.COM to User@gmail.com
        
        user = self.model(email=email, **extra_fields)
        # self.model = the User class this manager is attached to
        # **extra_fields = any other fields passed in (first_name, last_name, etc.)
        
        user.set_password(password)
        # set_password() hashes the password using bcrypt
        # = Hash::make() in Laravel
        # NEVER store raw passwords - this handles it automatically
        
        user.save(using=self.db)
        # using=self.db ensures it saves to the correct database
        # = $user->save() in laravel
        
        return user
    
    def create_superuser(self, email, password=None, **extra_fields):
        '''
        Creates a superuser (admin panel access).
        Called when you run: python manage.py createsuperuser
        '''
        
        # Force these fields to True for superusers
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('role', User.Role.ADMIN)
        
        if not extra_fields.get('is_staff'):
            raise ValueError('Superuser must have is_staff=True')
        if not self.extra.get('is_superuser'):
            raise ValueError('Superuser must have is_superuser=True')
        
        return self.create_user(email, password, **extra_fields)
    

class User(AbstractBaseUser, PermissionsMixin, TimeStampedModel):
    '''
    Fully custom User model.
    AbstractBaseUser gives you: password, last_login, is_active
    PermissionsMixin gives you: is_superuser, groups, user_permissions
    TimeStampedModel gives you: create_at, updated_at
    YOU define everything else
    '''    
    
    class Role(models.TextChoices):
        ADMIN = 'admin', 'Admin' # Full system access
        MANAGER = 'manager', 'Manager' # Can assign/manage tickets
        STAFF = 'staff', 'Staff' # Can only create/view own tickets
        
    # CORE AUTH FIELDS
    
    email = models.EmailField(
        max_length=255, unique=True
        # unique true = this is the login identifier
        # $table->unique() in Laravel's migration
    )
    
    # PERSONAL INFO
    
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    
    # OFFICE SYSTEM FIELDS
    
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.STAFF)
    
    department = models.CharField(max_length=100, blank=True, default='')
    
    phone = models.CharField(max_length=20, blank=True, default='')
    
    avatar = models.ImageField(
        upload_to='avatars/%Y/%m/',
        # saves to: MEDIA_ROOT/avatars/2025/03/filename.jpg
        null=True,
        blank=True
    )
    
    # STATUS AND PERMISSIONS
    