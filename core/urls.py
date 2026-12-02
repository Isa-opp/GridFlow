from django.urls import path,include
from .views import core, column, data, edit, fulldata,index

urlpatterns = [
     path('',core,name='core'),
     path('column',column,name='column'),
     path('data',data,name='data'),
     path('edit',edit,name='edit'),
     path('fulldata',fulldata,name='fulldata'),
     path('index',index,name='index')
]
