
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from .models import Profile, Skill, Experience, Education, Project, Category, Tag, Post, PostLike, Comment, ContactMessage
from django.contrib.auth.models import User


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = "__all__"


from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import serializers


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def validate_refresh(self, value):
        try:
            RefreshToken(value)
        except Exception:
            raise serializers.ValidationError(
                "Invalid or expired refresh token."
            )

        return value
class CurrentUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
        ]
        read_only_fields = fields


class ChangePasswordSerializer(serializers.Serializer):
    current_password = serializers.CharField(
        write_only=True
    )
    new_password = serializers.CharField(
        write_only=True
    )

    def validate_new_password(self, value):
        user = self.context["request"].user
        validate_password(value, user=user)
        return value

class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = [
            "id",
            "name",
            "category",
            "proficiency",
            "icon",
            "display_order",
            "is_featured",
        ]


class ExperienceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Experience
        fields = [
            "id",
            "company",
            "role",
            "employment_type",
            "location",
            "start_date",
            "end_date",
            "is_current",
            "description",
            "company_url",
            "display_order",
        ]

class EducationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Education
        fields = [
            "id",
            "institution",
            "degree",
            "field_of_study",
            "start_year",
            "end_year",
            "grade",
            "description",
        ]

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = [
            "id",
            "title",
            "slug",
            "summary",
            "description",
            "cover_image",
            "tech_stack",
            "category",
            "live_url",
            "github_url",
            "is_featured",
            "completed_date",
            "display_order",
        ]
        read_only_fields = ["slug"]


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = [
            "id",
            "name",
            "slug",
            "description",
        ]

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = [
            "id",
            "name",
            "slug",
        ]


class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = [
            "id",
            "title",
            "slug",
            "excerpt",
            "content",
            "cover_image",
            "category",
            "tags",
            "author",
            "status",
            "published_at",
            "views_count",
            "reading_time",
            "is_featured",
        ]
        read_only_fields = [
            "slug",
            "author",
            "published_at",
            "views_count",
            "reading_time",
        ]

class PostLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostLike
        fields = [
            "id",
            "post",
            "visitor_id",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "visitor_id",
            "created_at",
        ]

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = [
            "id",
            "post",
            "name",
            "email",
            "website",
            "content",
            "parent",
            "is_approved",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "is_approved",
            "created_at",
        ]


class CommentAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = [
            "id",
            "post",
            "name",
            "email",
            "website",
            "content",
            "parent",
            "is_approved",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]



class CommentModerationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = [
            "id",
            "post",
            "name",
            "email",
            "website",
            "content",
            "parent",
            "is_approved",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "created_at",
        ]

class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = [
            "id",
            "name",
            "email",
            "subject",
            "message",
            "is_read",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "created_at",
        ]              






