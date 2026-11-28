from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from portfolio.models import Skill


class SkillAPITests(APITestCase):
    def setUp(self):
        User = get_user_model()

        self.admin = User.objects.create_superuser(
            username="test_admin",
            email="admin@example.com",
            password="TestPassword123!",
        )

        self.regular_user = User.objects.create_user(
            username="test_user",
            password="TestPassword123!",
        )



    def test_anyone_can_view_skills(self):
        response = self.client.get("/api/skills/")

        self.assertEqual(response.status_code, 200)
    
    def test_anonymous_user_cannot_create_skill(self):
        response = self.client.post(
            "/api/skills/",
            {
                "name": "Docker",
                "category": "DEVOPS",
                "proficiency": 70,
            },
            format="json",
        )

        self.assertEqual(response.status_code, 401)

    
    def test_regular_user_cannot_create_skill(self):
        self.client.force_authenticate(user=self.regular_user)

    
    def test_superuser_can_create_skill(self):
        self.client.force_authenticate(user=self.admin)

        response = self.client.post(
            "/api/skills/",
            {
                "name": "Docker",
                "category": "DEVOPS",
                "proficiency": 70,
            },
            format="json",
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["name"], "Docker")
    

    def test_search_skills_by_name(self):
        Skill.objects.create(
            name="Python",
            category="BACKEND",
            proficiency=85,
        )
        Skill.objects.create(
            name="React",
            category="FRONTEND",
            proficiency=75,
        )

        response = self.client.get(
            "/api/skills/",
            {"search": "Python"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)
        self.assertEqual(
            response.data["results"][0]["name"],
            "Python",
        )

    
    def test_filter_skills_by_category(self):

        Skill.objects.create(
            name="Python",
            category="BACKEND",
            proficiency=85,
        )
        Skill.objects.create(
            name="React",
            category="FRONTEND",
            proficiency=75,
        )

        response = self.client.get(
            "/api/skills/",
            {"category": "BACKEND"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)
        self.assertEqual(
            response.data["results"][0]["name"],
            "Python",
        )
    

    
    def test_filter_featured_skills(self):

        Skill.objects.create(
            name="React",
            category="FRONTEND",
            proficiency=75,
            is_featured=True,
        )
        Skill.objects.create(
            name="Python",
            category="BACKEND",
            proficiency=85,
            is_featured=False,
        )

        response = self.client.get(
            "/api/skills/",
            {"is_featured": "true"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)
        self.assertEqual(
            response.data["results"][0]["name"],
            "React",
        )

    
    def test_order_skills_by_name(self):

        Skill.objects.create(
            name="React",
            category="FRONTEND",
            proficiency=75,
        )
        Skill.objects.create(
            name="Django",
            category="BACKEND",
            proficiency=85,
        )
        Skill.objects.create(
            name="Python",
            category="BACKEND",
            proficiency=80,
        )

        response = self.client.get(
            "/api/skills/",
            {"ordering": "name"},
        )

        self.assertEqual(response.status_code, 200)

        names = [
            skill["name"]
            for skill in response.data["results"]
        ]

        self.assertEqual(names, ["Django", "Python", "React"])
    

    def test_superuser_can_update_skill(self):

        skill = Skill.objects.create(
            name="React",
            category="FRONTEND",
            proficiency=70,
        )

        self.client.force_authenticate(user=self.admin)

        response = self.client.patch(
            f"/api/skills/{skill.id}/",
            {"proficiency": 75},
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["proficiency"], 75)

        skill.refresh_from_db()
        self.assertEqual(skill.proficiency, 75)        


    def test_regular_user_cannot_update_skill(self):

        skill = Skill.objects.create(
            name="React",
            category="FRONTEND",
            proficiency=70,
        )

        self.client.force_authenticate(user=self.regular_user)

        response = self.client.patch(
            f"/api/skills/{skill.id}/",
            {"proficiency": 90},
            format="json",
        )

        self.assertEqual(response.status_code, 403)

        skill.refresh_from_db()
        self.assertEqual(skill.proficiency, 70)
    
    
    
    def test_anonymous_user_cannot_update_skill(self):

        skill = Skill.objects.create(
            name="React",
            category="FRONTEND",
            proficiency=70,
        )

        response = self.client.patch(
            f"/api/skills/{skill.id}/",
            {"proficiency": 90},
            format="json",
        )

        self.assertEqual(response.status_code, 401)

        skill.refresh_from_db()
        self.assertEqual(skill.proficiency, 70)
    
    def test_skill_rejects_proficiency_above_100(self):        
        skill = Skill.objects.create(
            name="React",
            category="FRONTEND",
            proficiency=70,
        )

        self.client.force_authenticate(user=self.admin)

        response = self.client.patch(
            f"/api/skills/{skill.id}/",
            {"proficiency": 101},
            format="json",
        )

        self.assertEqual(response.status_code, 400)

        skill.refresh_from_db()
        self.assertEqual(skill.proficiency, 70)
    
    def test_skill_rejects_proficiency_below_1(self):

        

        skill = Skill.objects.create(
            name="React",
            category="FRONTEND",
            proficiency=70,
        )

        self.client.force_authenticate(user=self.admin)

        response = self.client.patch(
            f"/api/skills/{skill.id}/",
            {"proficiency": 0},
            format="json",
        )

        self.assertEqual(response.status_code, 400)

        skill.refresh_from_db()
        self.assertEqual(skill.proficiency, 70)

    def test_skill_accepts_minimum_proficiency(self):
        

        skill = Skill.objects.create(
            name="React",
            category="FRONTEND",
            proficiency=70,
        )

        self.client.force_authenticate(user=self.admin)

        response = self.client.patch(
            f"/api/skills/{skill.id}/",
            {"proficiency": 1},
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["proficiency"], 1)

        skill.refresh_from_db()
        self.assertEqual(skill.proficiency, 1)



    def test_skill_accepts_maximum_proficiency(self):
        skill = Skill.objects.create(
            name="React",
            category="FRONTEND",
            proficiency=70,
        )

        self.client.force_authenticate(user=self.admin)

        response = self.client.patch(
            f"/api/skills/{skill.id}/",
            {"proficiency": 100},
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["proficiency"], 100)

        skill.refresh_from_db()
        self.assertEqual(skill.proficiency, 100)

    
    def test_anyone_can_view_skill_detail(self):
        skill = Skill.objects.create(
            name="React",
            category="FRONTEND",
            proficiency=75,
        )

        response = self.client.get(
            f"/api/skills/{skill.id}/"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["name"], "React")
        self.assertEqual(response.data["proficiency"], 75)

    
    def test_anonymous_user_cannot_update_skill(self):
        skill = Skill.objects.create(
            name="React",
            category="FRONTEND",
            proficiency=75,
        )

        response = self.client.patch(
            f"/api/skills/{skill.id}/",
            {"proficiency": 90},
            format="json",
        )

        self.assertEqual(response.status_code, 401)

        skill.refresh_from_db()
        self.assertEqual(skill.proficiency, 75)
    

