from .views import dashboard, helpers, admin, import_players, export_players, session_summary, payments
from .services import renders
from django.urls import path


urlpatterns = [
    path("session/<uuid:uuid>/", dashboard.session_detail, name="session_detail"),

    # board
    path("session/<uuid:uuid>/board/", dashboard.court_board, name="court_board"),

    path(
        "session/<uuid:uuid>/session-history",
        dashboard.session_history,
        name="session_history",
    ),

    path('session/<uuid:uuid>/court/<int:court_id>/', 
        dashboard.single_court, 
        name='single_court'
    ),


    path('session/<uuid:uuid>/upcoming-match/<int:queue_number>/', 
        dashboard.upcoming_match, 
        name='upcoming_match'
    ),

    path('session/<uuid:uuid>/upcoming-matches/', 
            dashboard.upcoming_matches, 
            name='upcoming_matches'
    ),

    # admin
    path("session/<uuid:uuid>/admin/players/", admin.admin_players, name="admin_players"),
    path("session/<uuid:uuid>/admin/pairs/", admin.admin_pairs, name="admin_pairs"),
    path("session/<uuid:uuid>/admin/new-player/", admin.new_player, name="admin_new_player"),
    path("session/<uuid:uuid>/admin/switch-players/", admin.switch_players, name="admin_switch_players"),

    path(
        "session/<uuid:uuid>/add-player-to-session/",
        helpers.add_player_to_session,
        name="add_player_to_session",
    ),

    path(
        "session/<uuid:uuid>/pause-player-in-session/<int:player_id>/",
        helpers.pause_player_in_session,
        name="pause_player",
    ),

    path(
        "session/<uuid:uuid>/unpause-player-in-session/<int:player_id>/",
        helpers.unpause_player_in_session,
        name="unpause_player",
    ),

    path(
        "session/<uuid:uuid>/generate-upcoming-match/<int:queue_number>/",
        helpers.generate_upcoming_match,
        name="generate_upcoming_match",
    ),

    path(
        "session/<uuid:uuid>/add-upcoming-match-to-court/<int:court_id>/<int:upcoming_match_id>",
        helpers.add_upcoming_match_to_court,
        name="add_upcoming_match_to_court",
    ),

    path(
        "session/<uuid:uuid>/delete-upcoming-match/<int:upcoming_match_id>",
        helpers.delete_upcoming_match,
        name="delete_upcoming_match",
    ),
    path(
        "session/<uuid:uuid>/delete-upcoming-matches/<int:queue_number>/",
        helpers.delete_upcoming_matches,
        name="delete_upcoming_matches",
    ),

    path(
        "session/<uuid:uuid>/finish-match/<int:match_id>/",
        helpers.finish_match,
        name="finish_match",
    ),

    path(
        "session/<uuid:uuid>/add-court/",
        helpers.add_court,
        name="add_court",
    ),
    path(
        "session/<uuid:uuid>/release-court/<int:court_id>/",
        helpers.release_court,
        name="release_court",
    ),

    path(
        "session/<uuid:uuid>/add-pair/",
        helpers.add_pair,
        name="add_pair",
    ),

    path(
        "session/<uuid:uuid>/delete-pair/<int:pair_id>/",
        helpers.delete_pair,
        name="delete_pair",
    ),
    
    path(
        "session/<uuid:uuid>/add-new-player/",
        helpers.add_new_player,
        name="add_new_player",
    ),

    path(
        "session/<uuid:uuid>/switch-players/",
        helpers.switch_players,
        name="switch_players",
    ),

    path(
        "session/<uuid:uuid>/waiting-players/",
        renders.waiting_players,
        name="waiting_players",
    ),
    path(
        "session/<uuid:uuid>/paused-players/",
        renders.paused_players,
        name="paused_players",
    ),

    path(
        "payment/",
        payments.render_payment,
        name="render_payment",
    ),
    path(
        "payment/outstanding/",
        payments.render_outstanding_payment,
        name="render_outstanding_payment",
    ),
    path(
        "payment/toggle/<int:player_session_id>/",
        helpers.toggle_payment,
        name="toggle_payment",
    ),

    path('import-players/ebadders/', import_players.load_players_page_ebadders, name='import-players-ebadders'),
    path('import-players/superbadders/', import_players.load_players_page_superbadders, name='import-players-superbadders'),
    path('export-players/', export_players.export_players_page, name='export-players'),
    path('export-players/download/', export_players.export_players_download, name='export-players-download'),

    path("session/<uuid:uuid>/summary/", session_summary.session_summary, name='session_summary'),
]
