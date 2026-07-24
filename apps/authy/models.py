from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin

class CustomUserManager(BaseUserManager):

    def create_user(self, password, **extraField):
        user = self.model( **extraField)
        user.set_password(password)
        user.save()
        return user

    def set_password(self,password):
        self.model.set_password(self,raw_password=password)
        self.model.save()
        return self

    def create_superuser(self, **extraField):
        user = self.create_user(**extraField)
        user.is_staff = True
        user.save()
        return user


class UserModel(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    def __str__(self):
        return self.email

    class Meta:
        db_table = 'users'