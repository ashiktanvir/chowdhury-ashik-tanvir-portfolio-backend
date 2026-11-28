
from django.contrib import admin
from .models import ( 
    Profile, 
    Skill, 
    Experience, 
    Education, 
    Project, 
    Category, 
    Tag,
    Post,
    PostLike,
    Comment,
    ContactMessage
    )


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    
    list_display = (
        "full_name",
        "email",
        "years_of_experience",
        "is_available_for_hire",
        "updated_at",
    )

    search_fields = ("full_name", "email")
    list_filter = ("is_available_for_hire",)
    
    def has_add_permission(self, request):
        return not Profile.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "category",
        "proficiency",
        "display_order",
        "is_featured",
    )
    search_fields = ("name",)
    list_filter = ("category", "is_featured")    


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = (
        "role",
        "company",
        "employment_type",
        "start_date",
        "end_date",
        "is_current",
        "display_order",
    )
    search_fields = ("role", "company")
    list_filter = ("employment_type", "is_current")
    ordering = ("-start_date",)



@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = (
        "degree",
        "institution",
        "field_of_study",
        "start_year",
        "end_year",
        "grade",
    )
    search_fields = (
        "degree",
        "institution",
        "field_of_study",
    )
    list_filter = ("institution",)



@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "is_featured",
        "completed_date",
        "display_order",
    )
    search_fields = ("title", "summary", "description")
    list_filter = ("category", "is_featured")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "author",
        "status",
        "published_at",
        "reading_time",
        "is_featured",
    )
    search_fields = ("title", "excerpt", "content")
    list_filter = ("status", "category", "is_featured")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("tags",)
    readonly_fields = ("published_at", "reading_time", "views_count")

@admin.register(PostLike)
class PostLikeAdmin(admin.ModelAdmin):
    list_display = (
        "post",
        "visitor_id",
        "ip_address",
        "created_at",
    )
    search_fields = ("visitor_id", "ip_address", "post__title")
    list_filter = ("created_at",)
    readonly_fields = ("created_at",)

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "post",
        "is_approved",
        "parent",
        "created_at",
    )
    search_fields = (
        "name",
        "email",
        "content",
        "post__title",
    )
    list_filter = ("is_approved", "created_at")
    readonly_fields = ("created_at",)

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "email",
        "subject",
        "is_read",
        "created_at",
    )
    search_fields = (
        "name",
        "email",
        "subject",
        "message",
    )
    list_filter = ("is_read", "created_at")
    readonly_fields = ("created_at",)        


