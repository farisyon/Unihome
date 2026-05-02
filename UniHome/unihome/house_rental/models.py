from django.db import models

# Role Table
class Role(models.Model):
    role_name = models.CharField(max_length=100)

    def __str__(self):
        return self.role_name


# Universities Table
class University(models.Model):
    name = models.CharField(max_length=100)
    latitude = models.DecimalField(max_digits=10, decimal_places=7)
    longitude = models.DecimalField(max_digits=10, decimal_places=7)

    def __str__(self):
        return self.name


    
# User Table
class User(models.Model):
    user_name = models.CharField(max_length=100)
    user_email = models.EmailField(unique=True)
    user_password = models.CharField(max_length=100)
    user_phone = models.CharField(max_length=20)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    university = models.ForeignKey(University, on_delete=models.SET_NULL, null=True, blank=True)
    is_verified = models.BooleanField(default=False)  # Admin verification

    def __str__(self):
        return self.user_name


# Property Type Table
class PropertyType(models.Model):
    property_name = models.CharField(max_length=100)

    def __str__(self):
        return self.property_name


# Furniture Type Table
class FurnitureType(models.Model):
    furniture_name = models.CharField(max_length=100)

    def __str__(self):
        return self.furniture_name


# House Status Table
class HouseStatus(models.Model):
    status_name = models.CharField(max_length=100)

    def __str__(self):
        return self.status_name


# Facility Table
class Facility(models.Model):
    FACILITY_CATEGORY = [
        ('Indoor', 'Indoor'),
        ('Building', 'Building'),
    ]

    facility_name = models.CharField(max_length=100)
    facility_category = models.CharField(max_length=50, choices=FACILITY_CATEGORY)

    def __str__(self):
        return self.facility_name

# Station Table
class Station(models.Model):
    STATION_TYPE = [
        ('LRT', 'LRT'),
        ('MRT', 'MRT'),
        ('KTM', 'KTM'),
        ('Bus', 'Bus'),
    ]

    name = models.CharField(max_length=100)
    station_type = models.CharField(max_length=10, choices=STATION_TYPE)
    latitude = models.DecimalField(max_digits=10, decimal_places=7)
    longitude = models.DecimalField(max_digits=10, decimal_places=7)

    def __str__(self):
        return f"{self.name} ({self.station_type})"
    
# House Table
class House(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    property_type = models.ForeignKey(PropertyType, on_delete=models.CASCADE)
    furniture_type = models.ForeignKey(FurnitureType, on_delete=models.CASCADE)
    status = models.ForeignKey(HouseStatus, on_delete=models.CASCADE)

    house_name = models.CharField(max_length=100)
    address = models.CharField(max_length=150)
    city = models.CharField(max_length=100)
    postcode = models.IntegerField()
    size = models.IntegerField()
    price = models.IntegerField()
    room_number = models.IntegerField()
    house_description = models.CharField(max_length=255)
    latitude = models.DecimalField(max_digits=10, decimal_places=7)
    longitude = models.DecimalField(max_digits=10, decimal_places=7)

    # Proximity booleans
    near_university = models.BooleanField(default=False)
    near_bus_stop = models.BooleanField(default=False)
    near_lrt = models.BooleanField(default=False)
    near_food = models.BooleanField(default=False)

    # Facilities ManyToMany
    facilities = models.ManyToManyField(Facility, through='HouseFacility', blank=True)
    date_posted = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(auto_now=True)

# Link to actual University or LRT/Station
    university = models.ForeignKey(
        University, null=True, blank=True, on_delete=models.SET_NULL
    )

    lrt = models.ForeignKey(
        Station, null=True, blank=True, on_delete=models.SET_NULL,
        limit_choices_to={'station_type': 'LRT'}
    )

    def __str__(self):
        return self.house_name


# House Image Table
class HouseImage(models.Model):
    house = models.ForeignKey(House, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='house_images/')
    description = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return f"Image for {self.house.house_name}"


# Junction Table for House and Facility
class HouseFacility(models.Model):
    house = models.ForeignKey(House, on_delete=models.CASCADE)
    facility = models.ForeignKey(Facility, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.house.house_name} - {self.facility.facility_name}"

# Bookmark Table
class Bookmark(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookmarks')
    house = models.ForeignKey(House, on_delete=models.CASCADE, related_name='bookmarked_by')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'house')  # prevents the same house being bookmarked twice

    def __str__(self):
        return f"{self.user.user_name} bookmarked {self.house.house_name}"

