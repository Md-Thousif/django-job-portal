from django import forms
from .models import job,empform,seekerform


class jobforms(forms.ModelForm):
    class Meta:
        model=job
        fields=['title','company','description','skills_required','location','salary']

    def clean_title(self):
        title=self.cleaned_data['title']

        if not any(char.isalpha() for char in title):
            raise forms.ValidationError(
                "Job title must contain at least one letter."
            )
        return title

    def clean_company(self):
        company=self.cleaned_data['company']

        if not company.replace(' ','').isalpha():
            raise forms.ValidationError(
                "company name notbe a number."
            )
        return company
class empprofileform(forms.ModelForm):
    class Meta:
        model=empform
        fields=['name','number','location','Aboutme']

class seeprofileform(forms.ModelForm):
    class Meta:
        model=seekerform
        fields=['name','number','skill','education','resume','location','aboutme']



class resumeform(forms.Form):
    resume = forms.FileField()

    def clean_resume(self):
        file = self.cleaned_data['resume']

        allowed = ['.pdf', '.docx']
        extension = '.' + file.name.split('.')[-1].lower()

        if extension not in allowed:
            raise forms.ValidationError(
                'Only PDF and DOCX files are allowed.'
            )

        if file.size > 5 * 1024 * 1024:
            raise forms.ValidationError(
                'File size must be less than 5 MB.'
            )

        return file