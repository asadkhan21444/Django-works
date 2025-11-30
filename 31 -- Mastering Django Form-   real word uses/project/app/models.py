from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator

def validate_pin_length(value):
    if len(str(value)) !=6: 
        raise ValidationError('The PIN code must be exactly 6 digits.')
    

STATE_CHOICE =(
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
)

# Create your models here.

class Profile(models.Model):
    name = models.CharField(max_length=200)
    dob = models.DateField(auto_now=False, auto_now_add=False)
    gender = models.CharField(max_length=1)
    locality = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    pin = models.PositiveBigIntegerField( validators=[validate_pin_length],
                                         help_text= 'Enter 6-digit pin code')
    state =models.CharField(choices=STATE_CHOICE, max_length=100)
    mobile =models.CharField(max_length=10,
                             validators=[RegexValidator(regex=r'^\d{10}$')],
                             help_text='Enter a 10-digits mobile number')
    email = models.EmailField()
    job_city= models.CharField(max_length=50)
    profile_image = models.ImageField(upload_to='profileimg',blank=True)
    my_file = models.FileField(upload_to='doc', blank=True)