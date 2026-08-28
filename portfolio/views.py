from django.shortcuts import render

# Create your views here.
def portfolio_home(request):
    context = {
        'nombre': 'Pedro Suarez',
        'profesion': 'Desarrollador',
        'anios_experiencia': 8
    }
    return render(request, 'home.html', context)

def portfolio_services(request):
    context = {
        'servicios': [
         {'nombre': 'desarrollo web', 'descripcion':'sitios modernos'},
          {'nombre': 'consultoria', 'descripcion':'consultas tarot'},
           {'nombre': 'arquitectura', 'descripcion':'arquitectura robusta'}
    ]}
    return render(request, 'services.html', context)
    