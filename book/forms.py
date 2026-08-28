from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm,UserCreationForm

#ユーザーがログインするフォームの作成をする
class LoginForm(AuthenticationForm):

    use_required_attribute=False

    username = forms.CharField(
        required=True,
        error_messages={
            "reuqired":"ユーザー名を入力してください"
        },
        widget=forms.TelInput(
            attrs={"class":"username_input","placeholder":"ユーザー名"}
        )
    )

    password = forms.CharField(
        required=True,
        error_messages={
            "required":"パスワードを入力してください"
        },
        widget=forms.PasswordInput(
            attrs={"class":"password_input"}
        )
    )

#ユーザーを登録するフォームの作成
#DjangoのUserモデルに登録する
class UserRegisterForm(UserCreationForm):
    username = forms.CharField(
        required=True,
        label="ユーザー名",
        min_length=1,
        max_length=100,
        error_messages={
            "required":"ユーザー名を入力してください",
            "min_length":"ユーザー名は1文字以上入力してください",
            "max_length":"ユーザー名は100文字以下で入力してください"
        },
        widget=forms.TelInput(
            attrs={"class":"username_input","placeholder":"ユーザー名"}
        ),
    )
    email = forms.EmailField(
        required=True,
        label="メールアドレス",
        error_messages={
            "required":"メールアドレスを入力してください",
            "min_length":"メールアドレスは1文字以上入力してください",
            "max_length":"メールアドレスは100文字以下で入力してください"

        },
        widget=forms.EmailInput(
            attrs={"class":"email_input",}
        ),
    )
    password1 = forms.CharField(
        required=True,
        label="パスワード",
        min_length=1,
        max_length=100,
        error_messages={
            "required":True,
            "min_length":"パスワードは1文字以上入力してください",
            "max_length":"パスワードは100文字以下で入力してください"
        },
        widget=forms.PasswordInput(
            attrs={"class":"password_input",}
        ),
    )

    password2 = forms.CharField(
        required=True,
        label="ユーザー名",
        error_messages={
            "required":"確認用パスワード入力してください"
        },
        widget=forms.TelInput(
            attrs={"class":"checkPassword_input"}
        ),
    )
    use_required_attribute=False
    class Meta:
        model = User
        fields = ["username","email","password1","password2"]
