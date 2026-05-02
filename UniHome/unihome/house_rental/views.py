from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import *
from .models import *

def home(request):
    return render(request, 'rental/home.html')

def add_role(request):
    if request.method == 'POST':
        form = RoleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_role')
    else:
        form = RoleForm()
    return render(request, 'rental/add_role.html', {'form': form})

def list_role(request):
    roles = Role.objects.all()
    return render(request, 'rental/list_role.html', {'roles': roles})


# Add University Page
def add_university(request):
    if request.method == 'POST':
        form = UniversityForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_university')  
    else:
        form = UniversityForm()

    universities = University.objects.all() 
    return render(request, 'rental/add_university.html', {
        'form': form,
        'universities': universities
    })

# Delete University
def delete_university(request, uni_id):
    uni = get_object_or_404(University, id=uni_id)
    uni.delete()
    return redirect('add_university')

def list_university(request):
    universities = University.objects.all()
    return render(request, 'rental/list_university.html', {'universities': universities})

# Add User Page
def add_user(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_user')  # reload the same page to show updated list
    else:
        form = UserForm()

        # Display existing users data
        users = User.objects.all()
        return render(request, 'rental/add_user.html', {'form': form, 'users': users})
#Update user
def update_user(request, user_id):
    user_instance = get_object_or_404(User, id=user_id)
    # select_related is great here for performance!
    users = User.objects.select_related('role').all()

    if request.method == "POST":
        form = UserForm(request.POST, instance=user_instance)
        if form.is_valid():
            form.save()
            return redirect('admin_portal')
    else:
        form = UserForm(instance=user_instance)

    context = {
        'form': form,
        'users': users,
        'editing': True,
        'editing_user_id': user_id,
        'total_users': users.count(),
        # Optimization: use the 'users' list to count roles without hitting the DB again
        'agents_count': sum(1 for u in users if u.role.role_name.lower() == 'agent'),
        'owners_count': sum(1 for u in users if u.role.role_name.lower() == 'owner'),
        'total_houses': House.objects.count(),
    }
    return render(request, 'rental/admin_portal.html', context)

#Delete user
def delete_user(request, user_id):
    if request.method == 'POST':
        user_instance = get_object_or_404(User, id=user_id)
        user_instance.delete()
    return redirect('admin_portal')

#Verify user
def verify_user(request, user_id):
    if request.method == 'POST':
        user_instance = get_object_or_404(User, id=user_id)
        # Toggle boolean
        user_instance.is_verified = not user_instance.is_verified
        user_instance.save()
    return redirect('admin_portal')

# Add Property Type Page
def add_property(request):
    if request.method == 'POST':
        form = PropertyTypeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_property') 
    else:
        form = PropertyTypeForm()

    # Display existing property types data
    property_types = PropertyType.objects.all()
    return render(request, 'rental/add_property.html', {
        'form': form,
        'property_types': property_types
    })
# Add Furniture Type Page
def add_furniture(request):
    if request.method == 'POST':
        form = FurnitureTypeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_furniture') 
    else:
        form = FurnitureTypeForm()
    # Display existing furniture types data
    furniture_types = FurnitureType.objects.all()
    return render(request, 'rental/add_furniture.html', {
        'form': form,
        'furniture_types': furniture_types
    })

# Add Facility Page
def add_facility(request):
    if request.method == 'POST':
        form = FacilityForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_facility')  
    else:
        form = FacilityForm()
    # Display existing facilities data
    facilities = Facility.objects.all()
    return render(request, 'rental/add_facility.html', {
        'form': form,
        'facilities': facilities
    })

# Add House Page
def add_house(request):
    if request.method == 'POST':
        form = HouseForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            house = form.save()

            # Save uploaded images
            images = request.FILES.getlist('images')
            for img in images:
                HouseImage.objects.create(
                    house=house,
                    image=img
                )
            return redirect('add_house')
    else:
        form = HouseForm()

    houses = House.objects.all().order_by('-date_posted')
    universities = University.objects.all()
    lrts = Station.objects.all()

    return render(request, 'rental/add_house.html', {
        'form': form,
        'houses': houses,
        'universities': universities,
        'lrts': lrts
    })

# Edit House Data
def edit_house(request, house_id):
    # Get the house object or return 404 if not found
    house = get_object_or_404(House, id=house_id)

    if request.method == 'POST':
        form = HouseForm(request.POST, request.FILES, instance=house)  # bind existing house
        if form.is_valid():
            house = form.save()

            # Handle newly uploaded images
            images = request.FILES.getlist('images')
            for img in images:
                HouseImage.objects.create(house=house, image=img)

            return redirect('agent_dashboard')  # or redirect to a detail page
    else:
        form = HouseForm(instance=house)  # pre-fill form with existing data

    universities = University.objects.all()
    lrts = Station.objects.all()

    return render(request, 'rental/edit_house.html', {
        'form': form,
        'house': house,
        'universities': universities,
        'lrts': lrts,
    })

# Delete House Data
def delete_house(request, house_id):
    house = get_object_or_404(House, id=house_id)
    house.delete()
    return redirect('add_house')

# House Status Page
def house_status(request):
    if request.method == 'POST':
        form = HouseStatusForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('house_status')
    else:
        form = HouseStatusForm()

    # Display existing house statuses data
    statuses = HouseStatus.objects.all()
    return render(request, 'rental/house_status.html', {
        'form': form,
        'statuses': statuses
    })

# Station Page
def station_page(request):
    if request.method == 'POST':
        form = StationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('station')
    else:
        form = StationForm()

    stations = Station.objects.all()

    return render(request, 'rental/station.html', {
        'form': form,
        'stations': stations
    })

# House List Page
def house_list(request):
    # Prefetch images for better performance
    houses = House.objects.prefetch_related('images').order_by('-date_posted')
    houses = House.objects.select_related('user__role', 'property_type').all()

    # Get all options for the dropdowns
    property_types = PropertyType.objects.all()
    furniture_types = FurnitureType.objects.all()
    facilities = Facility.objects.all()
    bedroom_options = [1, 2, 3, 4, 5]

    # --- Get filter parameters ---
    city = request.GET.get('city')  # NEW: For the location search bar
    property_type_id = request.GET.get('property_type')
    price_min = request.GET.get('price_min')
    price_max = request.GET.get('price_max')
    room_number = request.GET.get('room_number')
    size_min = request.GET.get('size_min')
    size_max = request.GET.get('size_max')
    furniture_type_id = request.GET.get('furniture_type')
    facility_ids = request.GET.getlist('facility')

    # --- Apply filters ---
    if city:
        houses = houses.filter(city__icontains=city)  # Matches "Kuala" to "Kuala Lumpur"

    if property_type_id:
        houses = houses.filter(property_type_id=property_type_id)

    if furniture_type_id:
        houses = houses.filter(furniture_type_id=furniture_type_id)

    if price_min:
        houses = houses.filter(price__gte=price_min)

    if price_max:
        houses = houses.filter(price__lte=price_max)

    if room_number:
        houses = houses.filter(room_number=room_number)

    if size_min:
        houses = houses.filter(size__gte=size_min)

    if size_max:
        houses = houses.filter(size__lte=size_max)

    if facility_ids:
        for fid in facility_ids:
            houses = houses.filter(facilities__id=fid)

    # Clean up results
    houses = houses.distinct()

    # Create a dictionary for selected filters to keep values in the search bar
    # We use request.GET.get so the template can access them easily
    selected_filters = {
        'city': city,
        'property_type': property_type_id,
        'room_number': room_number,
        'price_min': price_min,
        'price_max': price_max,
        'size_min': size_min,
        'size_max': size_max,
        'furniture_type': furniture_type_id,
    }

    return render(request, 'rental/house_list.html', {
        'houses': houses,
        'property_types': property_types,
        'furniture_types': furniture_types,
        'facilities': facilities,
        'bedroom_options': bedroom_options,
        'selected_filters': selected_filters, # Updated dictionary
        'selected_facilities': facility_ids,
    })

# House Detail Page
def detail_house(request, house_id):
    house = get_object_or_404(House, id=house_id)
    return render(request, 'rental/detail_house.html', {'house': house})

#-------------------------------------------------------------------------------
def toggle_bookmark(request, house_id):
    house = get_object_or_404(House, id=house_id)
    bookmark, created = Bookmark.objects.get_or_create(user=request.user, house=house)

    if not created:
        # Already exists → remove bookmark
        bookmark.delete()
        return JsonResponse({'status': 'removed'})
    else:
        return JsonResponse({'status': 'added'})

def admin_dashboard(request):
    return render(request, "rental/admin_dashboard.html")

def admin_user_list(request):
    owners_agents = User.objects.filter(role_id__in=[2, 3])   # Owner & Agent
    students = User.objects.filter(role_id=4)                 # Student

    if request.method == "POST":
        # Update Owner/Agent
        for user in owners_agents:
            val = request.POST.get(f"verify_{user.id}")
            if val:
                user.is_verified = True if val == "True" else False
                user.save()
        # Update Students
        for user in students:
            val = request.POST.get(f"verify_{user.id}")
            if val:
                user.is_verified = True if val == "True" else False
                user.save()

        return redirect("admin_user_list")

    context = {
        "owners_agents": owners_agents,
        "students": students
    }
    return render(request, "rental/admin_user_list.html", context)


def user_dashboard(request):
    owners_agents = User.objects.filter(role__role_name__in=['Owner', 'Agent'])
    # remove is_verified untuk sementara
    houses = None
    selected_user = None

    if request.method == "POST":
        user_id = request.POST.get("user_id")
        if user_id:
            selected_user = User.objects.get(id=user_id)
            houses = House.objects.filter(user=selected_user)

    context = {
        "owners_agents": owners_agents,
        "houses": houses,
        "selected_user": selected_user
    }
    return render(request, "rental/user_dashboard.html", context)

# LOGIN PAGE
def login_view(request):
    error = None
    # Get role from URL or Form
    role_id = request.GET.get("role") or request.POST.get("role")

    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            # Match user based on credentials and role
            user = User.objects.get(
                user_email=email,
                user_password=password,
                role_id=role_id
            )

            # --- VALIDATION FOR AGENT (3) AND OWNER (2) ---
            if role_id in ["2", "3"] and not user.is_verified:
                error = "Account not verified. Please wait for admin approval."
            else:
                # Set Session Data
                request.session["user_id"] = user.id
                request.session["role_id"] = user.role_id

                # Redirect based on role
                if role_id == "1":
                    return redirect("admin_dashboard")
                elif role_id == "4":
                    return redirect("house_list")
                else:
                    return redirect("agent_dashboard")

        except User.DoesNotExist:
            error = "Invalid email or password."

    return render(request, "rental/login.html", {
        "error": error,
        "role_id": role_id
    })


# SIGN UP PAGE
def signup_view(request):
    role_id = request.GET.get("role") or request.POST.get("role")

    if request.method == "POST":
        User.objects.create(
            user_name=request.POST.get("name"),
            user_email=request.POST.get("email"),
            user_password=request.POST.get("password"),
            role_id=role_id,
            is_verified=False
        )
        return redirect(f"/login/?role={role_id}")

    return render(request, "rental/signup.html", {"role_id": role_id})


def admin_dashboard(request):
    if request.session.get("role_id") != 1:
        return redirect("login")
    return render(request, "rental/admin_dashboard.html")

def role_select(request):
    return render(request, "rental/role_select.html")

#ADMIN & OWNER DASHBOARD PAGE
def agent_dashboard(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    
    current_user = User.objects.get(id=user_id)
    houses = House.objects.filter(user_id=user_id).select_related('status', 'property_type').prefetch_related('images')

    active_count = houses.filter(status__status_name='Active').count()
    pending_count = houses.filter(status__status_name='Pending').count()

    context = {
        'houses': houses,
        'active_count': active_count,
        'pending_count': pending_count,
        'current_user': current_user,
    }
    return render(request, 'rental/agent_dashboard.html', context)

def admin_portal(request):
    users = User.objects.select_related('role').all()
    
    # Initialize an empty form for the "Add" mode
    form = UserForm()

    context = {
        'users': users,
        'form': form,
        'total_users': users.count(),
        'agents_count': User.objects.filter(role__role_name__iexact='Agent').count(),
        'owners_count': User.objects.filter(role__role_name__iexact='Owner').count(),
        'total_houses': House.objects.count(),
        'editing': False  # Modal will stay hidden
    }
    return render(request, 'rental/admin_portal.html', context)

#Bookmark Page / Saved Page
def toggle_bookmark(request, house_id):
    # Safety check: Ensure user is logged in
    if not request.session.get('user_id'): # Adjust this based on how you handle login
        return JsonResponse({'status': 'login_required'}, status=401)
    
    # Get the user and house objects
    current_user = User.objects.get(id=request.session['user_id'])
    house = get_object_or_404(House, id=house_id)
    
    # Toggle logic
    bookmark_query = Bookmark.objects.filter(user=current_user, house=house)
    
    if bookmark_query.exists():
        bookmark_query.delete()
        return JsonResponse({'status': 'removed'})
    else:
        Bookmark.objects.create(user=current_user, house=house)
        return JsonResponse({'status': 'added'})

def saved_house(request):
    user_id = request.session.get('user_id')
    user = User.objects.get(id=user_id)
    # Get all houses bookmarked by this user
    bookmarked_houses = House.objects.filter(bookmarked_by__user=user).select_related('user__role')
    return render(request, 'rental/saved_house.html', {'houses': bookmarked_houses})

#Profile Page
def profile(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login') # Redirect if not logged in

    # Get user details and count their bookmarks
    user = User.objects.select_related('role').get(id=user_id)
    saved_count = Bookmark.objects.filter(user=user).count()

    context = {
        'user': user,
        'saved_count': saved_count,
    }
    return render(request, 'rental/profile.html', context)

def update_profile(request):
    if request.method == "POST":
        user_id = request.session.get('user_id')
        
        try:
            user = User.objects.get(id=user_id)
            
            # Update fields from the form 'name' attributes
            user.user_name = request.POST.get('user_name')
            user.user_email = request.POST.get('user_email')
            
            # Save to database
            user.save()
            
            # Trigger the success message
            messages.success(request, "Profile updated successfully!")
            
        except User.DoesNotExist:
            messages.error(request, "User not found.")
            
        return redirect('profile')
    
    return redirect('profile')

def agent_house_detail(request, house_id):
    # 1. Fetch the specific house or return 404 if not found
    house = get_object_or_404(House, id=house_id)
    
    # 2. Get related data (facilities and images)
    # Note: .all() works because of the ManyToMany and Related_Name in your models
    facilities = house.facilities.all()
    images = house.images.all()
    
    # 3. Pass everything to the template
    context = {
        'house': house,
        'facilities': facilities,
        'images': images,
    }
    
    return render(request, 'rental/agent_house_detail.html', context)