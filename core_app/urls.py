from django.urls import path
from . import views

urlpatterns = [
    # Главная страница и категории
    path('', views.ad_list_view, name='ad_list'),
    path('category/<slug:slug>/', views.ad_list_view, name='category_list'),

    # CRUD объявлений и избранное
    path('ad/new/', views.ad_create_view, name='ad_create'),
    path('ad/<uuid:uuid>/', views.ad_detail_view, name='ad_detail'),
    path('ad/<uuid:uuid>/edit/', views.ad_update_view, name='ad_update'),
    path('ad/<uuid:uuid>/delete/', views.ad_delete_view, name='ad_delete'),
    path('ad/<uuid:uuid>/favorite/', views.toggle_favorite, name='toggle_favorite'),

    # Профиль пользователя
    path('profile/', views.profile_view, name='profile'),

    # Авторизация и регистрация
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Rest API
    path('api/ads/', views.api_ads, name='api_ads'),
    path('api/ads/<uuid:uuid>/', views.api_ad_detail, name='api_ad_detail'),
    path('api/categories/', views.api_categories, name='api_categories'),
    path('api/cities/', views.api_cities, name='api_cities'),

    # Отзывы к объявлениям
    path('ad/<uuid:uuid>/review/', views.add_review, name='add_review'),
]