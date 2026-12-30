import json
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Player


class ExportPlayersTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.admin = User.objects.create_superuser(
            username="admin",
            email="admin@example.com",
            password="password123",
        )
        self.user = User.objects.create_user(
            username="member",
            email="member@example.com",
            password="password123",
        )
        self.alice = Player.objects.create(
            name="  Alice  ",
            gender="F",
            mu=Decimal("28.50"),
            sigma=Decimal("3.25"),
        )
        self.bob = Player.objects.create(
            name="Bob",
            gender="M",
            mu=Decimal("24.00"),
            sigma=Decimal("4.00"),
        )

    def test_export_requires_superuser(self):
        for url_name in ("export-players", "export-players-download"):
            resp = self.client.get(reverse(url_name))
            self.assertEqual(resp.status_code, 302)

            self.client.force_login(self.user)
            resp = self.client.get(reverse(url_name))
            self.assertEqual(resp.status_code, 302)
            self.client.logout()

    def test_export_download_returns_v2_compatible_json(self):
        self.client.force_login(self.admin)
        resp = self.client.get(reverse("export-players-download"))

        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp["Content-Type"], "application/json; charset=utf-8")
        self.assertIn("attachment; filename=", resp["Content-Disposition"])

        data = json.loads(resp.content.decode("utf-8"))
        self.assertEqual(data["version"], 1)
        self.assertEqual(data["source"], "wai-badminton-tracker-v1")
        self.assertIn("exported_at", data)
        self.assertEqual(
            data["players"],
            [
                {"name": "Alice", "gender": "F", "mu": "28.50", "sigma": "3.25"},
                {"name": "Bob", "gender": "M", "mu": "24.00", "sigma": "4.00"},
            ],
        )

    def test_export_page_renders_json_and_download_link(self):
        self.client.force_login(self.admin)
        resp = self.client.get(reverse("export-players"))

        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, reverse("export-players-download"))
        self.assertContains(resp, "Alice")
        self.assertContains(resp, "28.50")

    def test_admin_action_exports_selected_players(self):
        self.client.force_login(self.admin)
        changelist_url = reverse("admin:core_player_changelist")
        resp = self.client.post(
            changelist_url,
            {
                "action": "export_players_json",
                "_selected_action": [str(self.alice.pk)],
            },
        )
        self.assertEqual(resp.status_code, 200)
        data = json.loads(resp.content.decode("utf-8"))
        self.assertEqual(
            data["players"],
            [{"name": "Alice", "gender": "F", "mu": "28.50", "sigma": "3.25"}],
        )
