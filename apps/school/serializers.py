from datetime import datetime, timedelta
from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from .models import TeacherModel

class TeacherReadSerializer(serializers.ModelSerializer):
    age = serializers.SerializerMethodField()

    class Meta:
        model = TeacherModel
        exclude = ['dni']

    def get_age(self, obj: TeacherModel):
        return (datetime.now().date() - obj.birth_date).days // 365


class TeacherSerializer(serializers.ModelSerializer):

    class Meta:
        model = TeacherModel
        fields = '__all__'

    def to_internal_value(self, data):
        return super().to_internal_value(data)

    def validate_first_name(self, value:str):
        if value.lower() == 'adolf':
            raise ValidationError("El primer nombre no puede ser 'Adolf'.")
        elif 'adolf' in value.lower():
            raise ValidationError("El primer nombre no puede contener 'Adolf'.")
        return value

    def validate(self, data: dict):
        if 'first_name' in data and 'last_name' in data:
            if 'a' in data.get('first_name') and 'a' in data.get('last_name'):
                raise serializers.ValidationError("El primer y segundo nombre no pueden tener la letra 'a'.")
        return super().validate(data)

    def create(self, validated_data: dict):
        print(f"Creating teacher with data: {validated_data}")
        return super().create(validated_data)

    def update(self, instance: TeacherModel, validated_data: dict):
        print(f"Updating teacher {instance} with data: {validated_data}")
        return super().update(instance, validated_data)

    # def to_representation(self, instance: TeacherModel):
    #     return TeacherReadSerializer(instance).data




class DataSerializer(serializers.Serializer):
    hola = serializers.CharField(max_length=10)
