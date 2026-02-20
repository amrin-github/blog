from django.urls import path

from new_app import views, admin_views, user_views

urlpatterns = [
    path("", views.login_view, name="login_view"),
    path("dashboard", views.dashboard, name="dashboard"),
    path("registration_form", views.registration_form, name="registration_form"),
    path("logout_view", views.logout_view, name="logout_view"),
    path("admin_base", admin_views.admin_base, name="admin_base"),
    path("user_base", user_views.user_base, name="user_base"),
    path("user_profile", user_views.user_profile, name="user_profile"),
    path("blog_post", user_views.blog_post, name="blog_post"),
    path("list_post", user_views.list_post, name="list_post"),
    path("view_all", user_views.view_all, name="view_all"),
    path("edit_profile/<int:id>", user_views.edit_profile, name="edit_profile"),
    path("edit_blog/<int:id>", user_views.edit_blog, name="edit_blog"),
    path("delete_blog/<int:id>", user_views.delete_blog, name="delete_blog"),
]