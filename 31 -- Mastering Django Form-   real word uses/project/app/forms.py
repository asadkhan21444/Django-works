from django import forms
from app.models import Profile

GENDER_CHOICES = (
    ('M', 'Male'),
    ('F', 'Female'),
    ('O', 'Other'),
)

JOB_CITY_CHOICES = [
    ('Karachi', 'Karachi'),
    ('Lahore', 'Lahore'),
    ('Islamabad', 'Islamabad'),
    ('Rawalpindi', 'Rawalpindi'),
    ('Faisalabad', 'Faisalabad'),
    ('Multan', 'Multan'),
    ('Hyderabad', 'Hyderabad'),
    ('Peshawar', 'Peshawar'),
    ('Quetta', 'Quetta'),
    ('Sialkot', 'Sialkot'),
    ('Gujranwala', 'Gujranwala'),
    ('Sukkur', 'Sukkur'),
    ('Bahawalpur', 'Bahawalpur'),
    ('Abbottabad', 'Abbottabad'),
    ('Mardan', 'Mardan'),
    ('Kasur', 'Kasur'),
    ('Sargodha', 'Sargodha'),
    ('Okara', 'Okara'),
    ('Dera Ghazi Khan', 'Dera Ghazi Khan'),
    ('Sheikhupura', 'Sheikhupura'),
    ('Jhelum', 'Jhelum'),
    ('Chiniot', 'Chiniot'),
    ('Vehari', 'Vehari'),
    ('Nawabshah', 'Nawabshah'),
    ('Mirpur Khas', 'Mirpur Khas'),
    ('Larkana', 'Larkana'),
    ('Khairpur', 'Khairpur'),
    ('Mingora', 'Mingora'),
    ('Kohat', 'Kohat'),
    ('Bannu', 'Bannu'),
    ('Gwadar', 'Gwadar'),
    ('Muzaffarabad', 'Muzaffarabad'),
    ('Skardu', 'Skardu'),
    ('Gilgit', 'Gilgit'),
    ('Hunza', 'Hunza'),
    ('Chitral', 'Chitral'),
    ('Swat', 'Swat'),
    ('Turbat', 'Turbat'),
    ('Dadu', 'Dadu'),
    ('Hafizabad', 'Hafizabad'),
    ('Mandi Bahauddin', 'Mandi Bahauddin'),
    ('Tando Adam', 'Tando Adam'),
    ('Jhang', 'Jhang'),
    ('Khuzdar', 'Khuzdar'),
    ('Rahim Yar Khan', 'Rahim Yar Khan'),
    ('Sahiwal', 'Sahiwal'),
    ('Haripur', 'Haripur'),
    ('Mansehra', 'Mansehra'),
    ('Attock', 'Attock'),
    ('Thatta', 'Thatta'),
]

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            'name', 'dob', 'gender', 'locality', 'city', 'pin', 'state',
            'mobile', 'email', 'job_city', 'profile_image', 'my_file'
        ]

        labels = {
            'name': 'Full Name',
            'dob': 'Date of Birth',
            'pin': 'Pin Code',
            'mobile': 'Mobile Number',
        }

        # ⚠️ Correct name is "help_texts" (not "help_text")
        help_texts = {
            'profile_image': 'Optional: Upload a profile image',
            'my_file': 'Optional: Attach any additional document (PDF, DOCX, etc.)'
        }
