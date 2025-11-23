from datetime import datetime, timedelta
from random import choices

from django.contrib.auth.models import AbstractUser
from django.core.validators import FileExtensionValidator
from django.db import models
from django.db.models import Choices
from rest_framework.fields import CharField
from shared.models import BaseModel

ORDENARY_USER , MANAGER, ADMIN= 'ordenary_user', 'manager', 'admin'
VIA_PHONE, VIA_EMAIL = 'via_phone', 'via_email'
NEW, CODE_VERIFIED, DONE , PHOTO_STEP = 'new', 'code_verified', 'done', 'photo_step'



class User(AbstractUser, BaseModel):
    USER_ROLES = (
        (ORDENARY_USER,ORDENARY_USER),
        (MANAGER,MANAGER),
        (ADMIN,ADMIN),

    )
    AUTH_TYPE_CHOICES = (
        (VIA_PHONE, VIA_PHONE),
        (VIA_EMAIL, VIA_EMAIL),
    )
    AUTH_STATUS = (
        (NEW, NEW),
        (CODE_VERIFIED, CODE_VERIFIED),
        (DONE, DONE),
        (PHOTO_STEP, PHOTO_STEP)
    )

    user_roles = models.CharField(max_length=31, choices=USER_ROLES, default=ORDENARY_USER)
    AUTH_TYPE = models.CharField(max_length=31, choices=AUTH_TYPE_CHOICES )
    AUTH_STATUS = models.CharField(max_length=31, choices=AUTH_STATUS, default=NEW)
    email = models.EmailField(null=True, blank=True, unique=True)
    phone_number = models.CharField(max_length=13, blank=True, null=True, unique=True)
    photo = models.ImageField(upload_to='user_photo/', null=True, blank=True,
                              validators=FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png' , 'heic', 'heif']))


    def __str__(self):
        return self.username

PHONE_EXPAIR , EMAIL_EXPAIR = 2 , 5

class UserConfermation(BaseModel):
    TYPE_CHOICS=(
        (VIA_PHONE,VIA_PHONE),
        (VIA_EMAIL, VIA_EMAIL)
    )
    code = models.CharField(max_length=4)
    verify_type = models.CharField(max_length=31 , choices=TYPE_CHOICS)
    user = models.ForeignKey('users.Usser', models.CASCADE, related_name='verify_codes')
    exprition_time = models.DateTimeField(null=False)
    is_confirmed = models.BooleanField(default=False)


    def __str__(self):
        return self.user

    def save(
        self,
        *args,
        **kwargs,
    ):
        if not self.pk:
            if self.verify_type == VIA_EMAIL:
                self.exprition_time= datetime.now() + timedelta(minutes=EMAIL_EXPAIR)
            else:
                self.exprition_time = datetime.now() + timedelta(minutes=PHONE_EXPAIR)





