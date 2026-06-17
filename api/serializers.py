from rest_framework import serializers

from .models import Comment,Building,ConstructionCompany

# class CompanySerializerForBuilding(serializers.ModelSerializer):
#     class Meta:
#         model=Building
#         fields='__all__'


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model=ConstructionCompany
        fields='__all__'

    def create(self, validated_data):
        buildings=validated_data.pop('buildings')
        company=ConstructionCompany.objects.create(**validated_data)

        buildings_list=[]

        for building in buildings:
            buildings_list.append(
                Building(company=company, **building)
            )
        Building.objects.bulk_create(buildings_list)
        return company

class BuildingSerializer(serializers.ModelSerializer):
    class Meta:
        model=Building
        fields='__all__'


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Comment
        fields=['id','text','user']
        read_only_fields=['user']





