from django.urls import path

from .views import EmployeeListCreateAPIView,EmployeeRetrieveUpdateDestroyAPIView,CompanyListCreateAPIView,CompanyRetrieveUpdateDestroyAPIView

urlpatterns = [
    path('employee-list-create/', EmployeeListCreateAPIView.as_view(), name='employee-list-create'),
    path('employee-retrieve-update-delete/<int:pk>/', EmployeeRetrieveUpdateDestroyAPIView.as_view(), name='employee-detail'),

    path('company-list-create/', CompanyListCreateAPIView.as_view(), name='company-list-create'),
    path('company-retrieve-update-delete/<int:pk>/', CompanyRetrieveUpdateDestroyAPIView.as_view(), name='company-detail'),
]

