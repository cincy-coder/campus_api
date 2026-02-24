from rest_framework import serializers
from .models import Student
from django.contrib.auth.password_validation import validate_password


class RegisterSerializer(serializers.ModelSerializer):

    class Meta:
        model = Student
        fields = ['username','email','password','department','year']

        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):

        user = Student.objects.create_user(**validated_data)

        return user