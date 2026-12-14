from django.urls import path
from .views import Index, Home, About, Service, Contact, Signin, Getsignin, Siginupdate, Sigindelete,Teammets

urlpatterns = [
    path('', Home, name='home'),
    path('about/', About, name='about'),
    path('service/', Service, name='service'),
    path('contact/', Contact, name='contact'),
    path('signin/', Signin, name='signin'),
    path('gsdata/', Getsignin, name='gsdata'),

    path('updata/<int:id>/', Siginupdate, name='updata'),
    path('dldata/<int:id>/', Sigindelete, name='dldata'),
    
    path('teammets/',Teammets,name='teammets')
]