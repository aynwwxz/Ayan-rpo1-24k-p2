from django.contrib import admin
from .models import Category, City, Ad, Favorite, Banner, Review


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ('name',)


@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_top', 'author', 'category', 'city', 'price', 'is_moderated', 'created_at')


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'ad')

    
@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'link')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['author', 'ad', 'rating', 'created_at']
    list_filter = ['rating']