from django.urls import path,include
from rest_framework.routers import SimpleRouter,DefaultRouter

from .views import(CompanyAPIViewSet,BuildingAPIViewSet,CommentAPIView)

router=DefaultRouter()
router.register('companies',CompanyAPIViewSet,basename='company')
router.register('building',BuildingAPIViewSet)


urlpatterns=[
    path(
        'buildings/<int:building_id>/comments/',
        CommentAPIView.as_view(
            {'get': 'list', 'post': 'create'}
        ),
        name='comment-list'
    ),

    path(
        'buildings/<int:building_id>/comments/<int:comment_id>',
        CommentAPIView.as_view({'get':'retrieve','put':'update','patch':'partial_update','delete':'destroy'}),
        name='comment-detail'),

    path('',include(router.urls)),

]