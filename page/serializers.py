# from dataclasses import fields
# from pyexpat.errors import messages

from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator

from .models import Company,Employee

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = ['id',
                  'company',
                  'full_name',
                  'salary',
                  'age',
                  'position',
                  'hired_at',]

    def validate_salary(self,value):
        if value<0:
            raise serializers.ValidationError("Salary 0 dan kichik bo'lmasligi kerak")
        return value

    def validate_age(self,value):
        if value<18:
            raise serializers.ValidationError("yosh 18dan kichik bo'lmasin")
        return value

    validators = [UniqueTogetherValidator(
        queryset=Employee.objects.all(),
        fields=['company', 'full_name'],
        message="Bu kompaniyada bunday odam mavjud"
    )]

    # def validate(self,data):
    #     if Employee.objects.filter(
    #         company = data ['company'],
    #         full_name = data ['full_name']
    #     ).exists():
    #         raise serializers.ValidationError("bir xil full_name 2 marta bo‘lmasin")
    #     return data


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ['id',
              'name',
              'adress',
              'created_at']




