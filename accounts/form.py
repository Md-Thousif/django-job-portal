from django.contrib.auth.forms import UserCreationForm
from .models import costomuser


class costomuserforms(UserCreationForm):
    class Meta:
        model=costomuser
        fields=['username','email','role']