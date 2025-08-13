from rest_framework import serializers
from .models import EquityIndexMaster, EquityIndexMarket, BondIndexMaster, BondIndexMarket

from django.contrib.auth.models import User

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            password=validated_data['password']
        )
        return user



class EquityIndexMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = EquityIndexMaster
        fields = '__all__'

class EquityIndexMarketSerializer(serializers.ModelSerializer):
    class Meta:
        model = EquityIndexMarket
        fields = '__all__'

class BondIndexMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = BondIndexMaster
        fields = '__all__'

class BondIndexMarketSerializer(serializers.ModelSerializer):
    class Meta:
        model = BondIndexMarket
        fields = '__all__'
