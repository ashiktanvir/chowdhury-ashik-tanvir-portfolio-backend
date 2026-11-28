from django.urls import path
from .views import (
    ProfileView,
    LogoutView,
    CurrentUserView,
    ChangePasswordView,
    SkillListCreateView,
    SkillDetailView,
    ExperienceListCreateView,
    ExperienceDetailView,
    EducationListCreateView,
    EducationDetailView,
    ProjectListCreateView,
    ProjectDetailView,
    CategoryListCreateView,
    CategoryDetailView,
    TagListCreateView,
    TagDetailView,
    PostListCreateView,
    PostDetailView,
    PostLikeToggleView,
    CommentListCreateView,
    CommentModerationView,
    ContactMessageListCreateView,
    ContactMessageDetailView,
    ContactMessageListCreateView,
    ContactMessageDetailView,

)

urlpatterns = [
    path("profile/", ProfileView.as_view(), name="profile"),
    path("auth/logout/", LogoutView.as_view(), name="logout"),
    path("auth/me/", CurrentUserView.as_view(), name="current-user"),
    path(
        "auth/change-password/",
        ChangePasswordView.as_view(),
        name="change-password",
    ),
    path("skills/", SkillListCreateView.as_view(), name="skill-list-create"),
    path(
    "skills/<int:pk>/",
    SkillDetailView.as_view(),
    name="skill-detail",
),
    path(
    "experiences/",
    ExperienceListCreateView.as_view(),
    name="experience-list-create",
),
path(
    "experiences/<int:pk>/",
    ExperienceDetailView.as_view(),
    name="experience-detail",
),
path(
    "education/",
    EducationListCreateView.as_view(),
    name="education-list-create",
),
path(
    "education/<int:pk>/",
    EducationDetailView.as_view(),
    name="education-detail",
),

path(
    "projects/",
    ProjectListCreateView.as_view(),
    name="project-list-create",
),
path(
    "projects/<int:pk>/",
    ProjectDetailView.as_view(),
    name="project-detail",
),
path(
    "categories/",
    CategoryListCreateView.as_view(),
    name="category-list-create",
),
path(
    "categories/<int:pk>/",
    CategoryDetailView.as_view(),
    name="category-detail",
),
path(
    "tags/",
    TagListCreateView.as_view(),
    name="tag-list-create",
),
path(
    "tags/<int:pk>/",
    TagDetailView.as_view(),
    name="tag-detail",
),
path(
    "posts/",
    PostListCreateView.as_view(),
    name="post-list-create",
),
path(
    "posts/<int:pk>/",
    PostDetailView.as_view(),
    name="post-detail",
),

path(
    "posts/<int:post_id>/like/",
    PostLikeToggleView.as_view(),
    name="post-like-toggle",
),

path(
    "comments/",
    CommentListCreateView.as_view(),
    name="comment-list-create",
),
path(
    "comments/<int:pk>/",
    CommentModerationView.as_view(),
    name="comment-moderation",
),

path(
    "contact/",
    ContactMessageListCreateView.as_view(),
    name="contact-list-create",
),
path(
    "contact/<int:pk>/",
    ContactMessageDetailView.as_view(),
    name="contact-detail",
),

path(
    "contact-messages/",
    ContactMessageListCreateView.as_view(),
    name="contact-message-list-create",
),
path(
    "contact-messages/<int:pk>/",
    ContactMessageDetailView.as_view(),
    name="contact-message-detail",
),

]