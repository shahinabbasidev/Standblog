from django import forms

from blog.models import Message


class ContactUsForm(forms.Form):
    name = forms.CharField(max_length=100 , label='Your Name')
    text = forms.CharField(max_length=100 , label='Your Message')

    def clean(self):
        name = self.cleaned_data.get('name')
        text = self.cleaned_data.get('text')
        if name==text:
            raise forms.ValidationError('Your name and text are same',code='error')

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if '%' in name:
            raise forms.ValidationError('You can not use this % in name',code='name_error')
        return name


class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = '__all__'
