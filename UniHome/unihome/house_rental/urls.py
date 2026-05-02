from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    # Role
    path('role/add/', views.add_role, name='add_role'),
    path('role/list/', views.list_role, name='list_role'),

    # University
    path('university/add/', views.add_university, name='add_university'),
    path('university/list/', views.list_university, name='list_university'),
    path('university/delete/<int:uni_id>/', views.delete_university, name='delete_university'),

# User
    path('user/add/', views.add_user, name='add_user'),
    path('delete-user/<int:user_id>/', views.delete_user, name='delete_user'),
    path('verify-user/<int:user_id>/', views.verify_user, name='verify_user'),
    path('update_user/<int:user_id>/', views.update_user, name='update_user'),

# Property, Furniture, Facility
    path('property/add/', views.add_property, name='add_property'),
    path('furniture/add/', views.add_furniture, name='add_furniture'),
    path('facility/add/', views.add_facility, name='add_facility'),


    path('house/add/', views.add_house, name='add_house'),
    path('house/delete/<int:house_id>/', views.delete_house, name='delete_house'),
    path('house/edit/<int:house_id>/', views.edit_house, name='edit_house'),

    path('house/status/', views.house_status, name='house_status'),

    path('station/', views.station_page, name='station'),

    # House List Page
    path('house_list/', views.house_list, name='house_list'),

    # House Detail Page
    path('house/<int:house_id>/', views.detail_house, name='detail_house'),
    path('bookmark/<int:house_id>/', views.toggle_bookmark, name='toggle_bookmark'),

    path("admin_panel/dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("admin_panel/users/", views.admin_user_list, name="admin_user_list"),
    path("user/dashboard/", views.user_dashboard, name="user_dashboard"),

    path("role/", views.role_select, name="role_select"),
    path("login/", views.login_view, name="login"),
    path("signup/", views.signup_view, name="signup"),

   path("agent_dashboard", views.agent_dashboard, name="agent_dashboard"),

   path('admin_portal/', views.admin_portal, name='admin_portal'),
    #path('admin/verify/<int:user_id>/', views.verify_user, name='verify_user'),

    path('toggle-bookmark/<int:house_id>/', views.toggle_bookmark, name='toggle_bookmark'),
    path('saved-house/', views.saved_house, name='saved_house'),

    path('profile', views.profile, name='profile'),
    path('profile/update/', views.update_profile, name='update_profile'),
    #path('agent_house_detail', views.agent_house_detail, name='agent_house_detail'),
    path('house/detail/<int:house_id>/', views.agent_house_detail, name='agent_house_detail'),
]
