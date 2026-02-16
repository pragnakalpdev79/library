from django.contrib.auth.models import AbstractBaseUser
from django.db import models
import uuid

class User(AbstractBaseUser):
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=200)
    password = models.CharField()
    id = models.UUIDField(primary_key=True,
                          default = uuid.uuid4,
                          editable = False)
    USERNAME_FIELD = 'email'