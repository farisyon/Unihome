from django import forms
from .models import *

# Role Form
class RoleForm(forms.ModelForm):
    class Meta:
        model = Role
        fields = ['role_name']

# University Form
class UniversityForm(forms.ModelForm):
    class Meta:
        model = University
        fields = ['name', 'latitude', 'longitude']

# User Form
class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['user_name', 'user_email',  'user_phone', 'role', 'university']
        
    def __init__(self, *args, **kwargs):
        super(UserForm, self).__init__(*args, **kwargs)
        
        # Check if we are updating an existing user (instance has a Primary Key)
        if self.instance and self.instance.pk:
            self.fields['role'].disabled = True
# Property Type Form
class PropertyTypeForm(forms.ModelForm):
    class Meta:
        model = PropertyType
        fields = ['property_name']
        widgets = {
            'property_name': forms.TextInput(attrs={'placeholder': 'Enter property type'}),
        }

# Furniture Type Form
class FurnitureTypeForm(forms.ModelForm):
    class Meta:
        model = FurnitureType
        fields = ['furniture_name']
        widgets = {
            'furniture_name': forms.TextInput(attrs={'placeholder': 'Enter furniture type'}),
        }

# House Status Form
class HouseStatusForm(forms.ModelForm):
    class Meta:
        model = HouseStatus
        fields = ['status_name']

# Facility Form
class FacilityForm(forms.ModelForm):
    class Meta:
        model = Facility
        fields = ['facility_name', 'facility_category']
        widgets = {
            'facility_name': forms.TextInput(attrs={'placeholder': 'Enter facility name'}),
            'facility_category': forms.Select(),
        }

from django import forms
from .models import House, User, Facility, Station, University

class HouseForm(forms.ModelForm):
    class Meta:
        model = House
        fields = [
            'user',
            'property_type',
            'furniture_type',
            'status',
            'house_name',
            'address',
            'city',
            'postcode',
            'size',
            'price',
            'room_number',
            'house_description',
            'latitude',
            'longitude',
            'near_university',
            'university',
            'near_lrt',
            'lrt',
            'near_bus_stop',
            'near_food',
            'facilities',
        ]

        widgets = {
            'house_description': forms.Textarea(attrs={'rows': 3}),
            'facilities': forms.CheckboxSelectMultiple(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Filter users: only Owner (2) and Agent (3)
        self.fields['user'].queryset = User.objects.filter(role__id__in=[2, 3])

        # Limit LRT dropdown to LRT stations only
        self.fields['lrt'].queryset = Station.objects.filter(station_type='LRT')

        # University dropdown
        self.fields['university'].queryset = University.objects.all()
        self.fields['university'].empty_label = "Select University"

# House Image Form
class HouseImageForm(forms.ModelForm):
    class Meta:
        model = HouseImage
        fields = ['house', 'image', 'description']

# Station Form
class StationForm(forms.ModelForm):
    class Meta:
        model = Station
        fields = ['name', 'station_type', 'latitude', 'longitude']
