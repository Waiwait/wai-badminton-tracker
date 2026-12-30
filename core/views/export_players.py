import json

from django.contrib.auth.decorators import user_passes_test
from django.http import HttpResponse
from django.shortcuts import render
from django.utils import timezone

from ..models import Player
from ..services.permissions import is_admin


def build_players_export_payload(queryset=None):
    """Build a v2-compatible JSON-serializable export payload for players."""
    qs = queryset if queryset is not None else Player.objects.all()
    players = [
        {
            "name": player.name.strip(),
            "gender": player.gender,
            "mu": str(player.mu),
            "sigma": str(player.sigma),
        }
        for player in qs.order_by("name", "id")
    ]
    return {
        "version": 1,
        "source": "wai-badminton-tracker-v1",
        "exported_at": timezone.now().isoformat(),
        "players": players,
    }


def build_players_export_response(queryset=None, filename="wai-badminton-players.json"):
    payload = build_players_export_payload(queryset=queryset)
    response = HttpResponse(
        json.dumps(payload, indent=2),
        content_type="application/json; charset=utf-8",
    )
    response["Content-Disposition"] = f'attachment; filename="{filename}"'
    return response


@user_passes_test(is_admin)
def export_players_page(request):
    payload = build_players_export_payload()
    context = {
        "player_count": len(payload["players"]),
        "players_json": json.dumps(payload, indent=2),
    }
    return render(request, "export/export_players.html", context)


@user_passes_test(is_admin)
def export_players_download(request):
    return build_players_export_response()
