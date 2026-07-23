from django.contrib.auth import get_user_model
from rest_framework import serializers

Student = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=False)

    class Meta:
        model = Student
        fields = [
            'id',
            'username',
            'email',
            'phone_number',
            'address',
            'password',
        ]
        read_only_fields = ['slug', 'google_id', 'avatar_url', 'provider']

    def create(self, validated_data):
        password = validated_data.pop('password', None)
        return Student.objects.create_user(
            password=password,
            **validated_data,
        )
