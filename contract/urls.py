from django.urls import path
from .views import (
    BranchListView, BranchDetailView,
    ProcessListView, ProcessDetailView,
    DealListView, DealDetailView)

urlpatterns = [
    path('branches/', BranchListView.as_view()),
    path('branches/<int:pk>/', BranchDetailView.as_view()),
    path('processes/', ProcessListView.as_view()),
    path('processes/<int:pk>/', ProcessDetailView.as_view()),
    path('deals/', DealListView.as_view()),
    path('deals/<int:pk>/', DealDetailView.as_view()),
]