from rest_framework import serializers
from users.models import CustomUser

class Register(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ["first_name", "last_name", "middle_name", "email", "password", "password2"]

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError("Пароль не совпадает")
        return data

    def create(self, validated_data):
        validated_data.pop('password2')
        return CustomUser.objects.create_user(**validated_data)

class Profile(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ["first_name", "last_name", "middle_name", "email"]

class Delete(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ["is_active"]
