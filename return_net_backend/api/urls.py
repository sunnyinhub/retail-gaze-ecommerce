from django.urls import path
from .views import FindMatchView

urlpatterns = [
    # This creates the endpoint: http://127.0.0.1:8000/api/match/
    path('match/', FindMatchView.as_view(), name='find-match'),
]