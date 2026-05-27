from django import forms
from .models import Profile
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

# 1aad: class 
class CreateUserForm(UserCreationForm):
    #2aad:waxan qorayna field-yada dheeriga ah iyo kuwa waxa lagabadalayo.
    email= forms.EmailField(required=True)
    phone= forms.CharField(max_length=15, label='phone')
    #3aad: class meta
    class Meta:
        #4aad: qayxid model-ka 
        model = User 
        #5aad: input-yada kaso muuqanaya form-ka 
        fields = ['username', 'email', 'phone']
    # save  -- function
    def save(self, commit=True):
        # 1. Soo qaad xogta asaasiga ah (Username & Password)
        user = super().save(commit=False)
        # 2. EMAIL: Ka soo saar form-ka kuna shub User-ka
        user.email= self.cleaned_data.get('email')
        if commit:
            user.save()
            profile, create = Profile.objects.get_or_create(user=user)
            # 3. PHONE: Halkan ayaan ku badbaadinaynaa Phone-ka
            # Waxaan abuureynaa Profile cusub oo ku xiran User-kan hadda dhashay
            profile.phone = self.cleaned_data.get('phone')
            profile.save()
        #end 
        return user

        
    