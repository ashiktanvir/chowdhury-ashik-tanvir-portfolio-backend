from django.contrib.auth import update_session_auth_hash
from .serializers import CurrentUserSerializer
from rest_framework import generics
from .models import Profile, Skill, Post, PostLike, Comment, ContactMessage
from .serializers import ProfileSerializer
from .permissions import IsOwnerOrReadOnly
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from .serializers import (
    ChangePasswordSerializer, 
    SkillSerializer, 
    Experience, 
    ExperienceSerializer, 
    Education, 
    EducationSerializer,
    Project,
    ProjectSerializer,
    Category,
    CategorySerializer,
    Tag,
    TagSerializer,
    Post,
    PostSerializer,
    PostLike,
    CommentSerializer,
    ContactMessageSerializer,
    CommentAdminSerializer,
    )
from .serializers import LogoutSerializer

from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateAPIView,
)
from django.shortcuts import get_object_or_404
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle
from rest_framework.throttling import AnonRateThrottle
from .throttles import CommentRateThrottle, ContactMessageRateThrottle


# Create your views here.

class ProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [IsOwnerOrReadOnly]

    def get_object(self):
        return Profile.objects.get(singleton=1)

class SkillListCreateView(generics.ListCreateAPIView):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer
    permission_classes = [IsOwnerOrReadOnly]

    search_fields = ["name", "category"]
    filterset_fields = ["category", "is_featured"]

class SkillDetailView(generics.RetrieveUpdateAPIView):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer
    permission_classes = [IsOwnerOrReadOnly]


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = LogoutSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            refresh_token = RefreshToken(
                serializer.validated_data["refresh"]
            )
            refresh_token.blacklist()

        except TokenError:
            return Response(
                {"detail": "Invalid or expired refresh token."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {"detail": "Successfully logged out."},
            status=status.HTTP_200_OK,
        )

class CurrentUserView(generics.RetrieveAPIView):
    serializer_class = CurrentUserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user


class ChangePasswordView(generics.GenericAPIView):
    serializer_class = ChangePasswordSerializer
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = self.get_serializer(
            data=request.data
        )
        serializer.is_valid(raise_exception=True)

        user = request.user

        if not user.check_password(
            serializer.validated_data["current_password"]
        ):
            return Response(
                {"current_password": "Incorrect password."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        user.set_password(
            serializer.validated_data["new_password"]
        )
        user.save()

        return Response(
            {"detail": "Password changed successfully."},
            status=status.HTTP_200_OK,
        )


class ExperienceListCreateView(generics.ListCreateAPIView):
    queryset = Experience.objects.all()
    serializer_class = ExperienceSerializer
    permission_classes = [IsOwnerOrReadOnly]

    search_fields = ["company", "role", "description"]
    filterset_fields = ["employment_type", "is_current"]
    ordering_fields = ["start_date", "company", "display_order"]


class ExperienceDetailView(generics.RetrieveUpdateAPIView):
    queryset = Experience.objects.all()
    serializer_class = ExperienceSerializer
    permission_classes = [IsOwnerOrReadOnly]


class EducationListCreateView(generics.ListCreateAPIView):
    queryset = Education.objects.all()
    serializer_class = EducationSerializer
    permission_classes = [IsOwnerOrReadOnly]

    search_fields = ["institution", "degree", "field_of_study"]
    ordering_fields = ["start_year", "end_year", "institution"]


class EducationDetailView(generics.RetrieveUpdateAPIView):
    queryset = Education.objects.all()
    serializer_class = EducationSerializer
    permission_classes = [IsOwnerOrReadOnly]


class ProjectListCreateView(generics.ListCreateAPIView):
    queryset = Project.objects.prefetch_related("tech_stack").all()
    serializer_class = ProjectSerializer
    permission_classes = [IsOwnerOrReadOnly]

    search_fields = ["title", "summary", "description"]
    filterset_fields = ["category", "is_featured"]
    ordering_fields = ["title", "completed_date", "display_order"]


class ProjectDetailView(generics.RetrieveUpdateAPIView):
    queryset = Project.objects.prefetch_related("tech_stack").all()
    serializer_class = ProjectSerializer
    permission_classes = [IsOwnerOrReadOnly]


class CategoryListCreateView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsOwnerOrReadOnly]

    search_fields = ["name", "description"]
    ordering_fields = ["name"]


class CategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsOwnerOrReadOnly]


class TagListCreateView(generics.ListCreateAPIView):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [IsOwnerOrReadOnly]

    search_fields = ["name"]
    ordering_fields = ["name"]


class TagDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [IsOwnerOrReadOnly]


class PostListCreateView(generics.ListCreateAPIView):
    serializer_class = PostSerializer
    permission_classes = [IsOwnerOrReadOnly]

    search_fields = ["title", "excerpt", "content"]
    filterset_fields = ["category", "tags", "status", "is_featured"]
    ordering_fields = ["published_at", "title", "views_count"]

    def get_queryset(self):
        queryset = Post.objects.select_related(
            "category", "author"
        ).prefetch_related("tags")

        user = self.request.user

        if user.is_authenticated and user.is_superuser:
            return queryset.all()

        return queryset.filter(status="PUBLISHED")

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class PostDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PostSerializer
    permission_classes = [IsOwnerOrReadOnly]

    def get_queryset(self):
        queryset = Post.objects.select_related(
            "category", "author"
        ).prefetch_related("tags")

        user = self.request.user

        if user.is_authenticated and user.is_superuser:
            return queryset.all()

        return queryset.filter(status="PUBLISHED")

class PostLikeToggleView(APIView):
    permission_classes = [AllowAny]

    def post(self, request, post_id):
        visitor_id = request.headers.get("X-Visitor-Id", "").strip()

        if not visitor_id:
            return Response(
                {"detail": "X-Visitor-Id header is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if len(visitor_id) > 36:
            return Response(
                {"detail": "X-Visitor-Id must not exceed 36 characters."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        post = get_object_or_404(
            Post,
            pk=post_id,
            status="PUBLISHED",
        )

        ip_address = self.get_client_ip(request)

        like, created = PostLike.objects.get_or_create(
            post=post,
            visitor_id=visitor_id,
            defaults={"ip_address": ip_address},
        )

        if created:
            return Response(
                {
                    "liked": True,
                    "detail": "Post liked successfully.",
                },
                status=status.HTTP_201_CREATED,
            )

        like.delete()

        return Response(
            {
                "liked": False,
                "detail": "Post unliked successfully.",
            },
            status=status.HTTP_200_OK,
        )

    @staticmethod
    def get_client_ip(request):
        # Use REMOTE_ADDR unless a trusted proxy is configured.
        return request.META.get("REMOTE_ADDR")

class CommentListCreateView(generics.ListCreateAPIView):
    serializer_class = CommentSerializer
    throttle_classes = [CommentRateThrottle]

    def get_permissions(self):
        if self.request.method == "POST":
            return [AllowAny()]
        return [AllowAny()]

    def get_queryset(self):
        return Comment.objects.filter(
            post__status="PUBLISHED",
            is_approved=True,
        ).select_related("post")

    def perform_create(self, serializer):
        post = generics.get_object_or_404(
            Post,
            pk=self.request.data.get("post"),
            status="PUBLISHED",
        )

        parent_id = self.request.data.get("parent")
        if parent_id:
            parent = generics.get_object_or_404(
                Comment,
                pk=parent_id,
                post=post,
                is_approved=True,
            )
            serializer.save(post=post, parent=parent)
        else:
            serializer.save(post=post)


class CommentModerationView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentAdminSerializer
    permission_classes = [IsAdminUser]

class ContactMessageListCreateView(generics.ListCreateAPIView):
    serializer_class = ContactMessageSerializer

    def get_permissions(self):
        if self.request.method == "POST":
            return [AllowAny()]

        return [IsAdminUser()]

    def get_queryset(self):
        return ContactMessage.objects.all()

    def perform_create(self, serializer):
        serializer.save()

    def get_throttles(self):
        if self.request.method == "POST":
            return [ContactMessageRateThrottle()]

        return []   
class ContactMessageDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    permission_classes = [IsAdminUser]  

class ContactMessageListCreateView(generics.ListCreateAPIView):
    serializer_class = ContactMessageSerializer
    throttle_classes = [ContactMessageRateThrottle]

    def get_permissions(self):
        if self.request.method == "POST":
            return [AllowAny()]
        return [IsAdminUser()]

    def get_queryset(self):
        return ContactMessage.objects.all()


class ContactMessageDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    permission_classes = [IsAdminUser]

               







