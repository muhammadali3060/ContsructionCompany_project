from django.shortcuts import render
from rest_framework.generics import get_object_or_404
from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ModelViewSet
from rest_framework import permissions
from rest_framework.permissions import IsAuthenticated
from .models import ConstructionCompany,Building,Comment
from .serializers import CompanySerializer,BuildingSerializer,CommentSerializer
# from .permissions import MyIsAuthenticatedOrReadOnly,CommentAuthorPermission



class CompanyAPIViewSet(ModelViewSet):
    #queryset =ConstructionCompany.objects.all()
    serializer_class =CompanySerializer
    # permission_classes =[permissions.AllowAny]

    def get_queryset(self):
        return ConstructionCompany.objects.all().prefetch_related('building')


class BuildingAPIViewSet(ModelViewSet):
    queryset = Building.objects.all().select_related('company')
    serializer_class =BuildingSerializer
    # permission_classes = [permissions.AllowAny]


class CommentAPIView(ModelViewSet):
    queryset = Comment.objects.all().prefetch_related()
    serializer_class = CommentSerializer
    # permission_classes = [IsAuthenticated]
    # permission_classes = [AllowAny]
    # permission_classes = [MyIsAuthenticatedOrReadOnly,CommentAuthorPermission]
    lookup_field = 'pk'
    lookup_url_kwarg ='comment_id'

    def get_queryset(self):
        return Comment.objects.filter(building_id=self.kwargs.get('building_id'))

    def perform_create(self, serializer):
        building=get_object_or_404(Building,pk=self.kwargs.get('building_id'))
        serializer.validated_data['building'] = building
        serializer.validated_data['user'] = self.request.user
        serializer.save()
        return serializer









