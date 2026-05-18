from django import forms
from .models import User, Support, Ticket
import re


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['full_name', 'email', 'about', 'image']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'نام و نام خانوادگی'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'ایمیل'}),
            'about': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'درباره من'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
        }
        labels = {
            'full_name': 'نام و نام خانوادگی',
            'email': 'ایمیل',
            'about': 'درباره من',
            'image': 'عکس پروفایل',
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email:
            qs = User.objects.filter(email=email).exclude(pk=self.instance.pk)
            if qs.exists():
                raise forms.ValidationError("این ایمیل قبلاً ثبت شده است.")
            return email


class MobileForm(forms.Form):
    mobile = forms.CharField(
        max_length=20,
        label="شماره موبایل",
        widget=forms.TextInput(attrs={
            'placeholder': 'شماره موبایل خود را وارد کنید',
            'class': 'w-full py-2 px-3 border-2 border-gray-300 rounded-xl focus:border-[#DAA520] focus:outline-none transition-colors'
            ,  # اختیاری، برای استایل دادن
            'autocomplete': 'tel'
        })
    )

    def clean_mobile(self):
        m = self.cleaned_data["mobile"].strip()
        # تبدیل ارقام فارسی به انگلیسی + حذف غیرعددی‌ها
        persian_digits = "۰۱۲۳۴۵۶۷۸۹"
        for i, d in enumerate(persian_digits):
            m = m.replace(d, str(i))
        m = re.sub(r"\D", "", m)
        # نرمال‌سازی رایج ایران
        if m.startswith("98") and len(m) == 12:
            m = "0" + m[2:]
        if not re.fullmatch(r"09\d{9}", m):
            raise forms.ValidationError("شماره موبایل نامعتبر است.")
        return m


# ----------------------------
# فرم تایید کد OTP
# ----------------------------
class OTPVerificationForm(forms.Form):
    otp = forms.CharField(
        max_length=6,
        label='کد تایید',
        widget=forms.TextInput(attrs={
            'placeholder': '******',
            'class': 'form-control',
            'maxlength': 6,
            'autocomplete': 'off'
        })
    )

    def clean_otp(self):
        otp = self.cleaned_data['otp']
        if not otp.isdigit() or len(otp) != 6:
            raise forms.ValidationError("کد تایید فقط باید شامل 6 عدد باشد")
        return otp


# ----------------------------
# فرم پشتیبانی
# ----------------------------
class SupportForm(forms.ModelForm):
    class Meta:
        model = Support
        fields = ['subject', 'full_name', 'phone', 'email', 'department', 'message']
        widgets = {
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'موضوع'
            }),
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'نام و نام خانوادگی'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'شماره موبایل'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'ایمیل'
            }),
            'department': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'انتخاب کنبد'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'پیام خود را وارد کنید..',
                'rows': 4
            }),
        }


class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['fullname', 'email', 'subject','message']
        widgets = {
            'fullname': forms.TextInput(attrs={
                'class': 'input-field',
                'placeholder': 'نام و نام خانوادگی'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'input-field',
                'placeholder': 'ایمیل'
            }),
            'subject': forms.TextInput(attrs={
                'placeholder': 'موضوع'
            }),
            'message': forms.Textarea(attrs={
                'class': 'input-field',
                'rows': 5,
                'placeholder': 'پیام شما...'
            }),
        }
