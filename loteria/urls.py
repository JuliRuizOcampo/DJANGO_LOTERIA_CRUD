from django.urls import path
from . import views

app_name = 'loteria'

urlpatterns = [
    path('', views.registrar_numero, name='inicio'),
    path('registrar/', views.registrar_numero, name='registrar'),
    path('registros/', views.lista_numeros, name='lista'),
    path('<int:pk>/', views.detalle_numero, name='detalle'),
    path('<int:pk>/editar/', views.editar_numero, name='editar'),
    path('<int:pk>/eliminar/', views.eliminar_numero, name='eliminar'),
    path('exito/', views.registro_exitoso, name='registro_exitoso'),
]
