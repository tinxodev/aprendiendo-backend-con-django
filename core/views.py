from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


    


def saludar(request):
    return render(request, 'saludo.html', {'name': 'martin'})











# se usa request en esta funcion porque en el backend 
# se comunica a travez de consultas que van hacia urls.py
# agregué la variable nombre a la funcion saludar para que 
# retorne un string como url y asi cuando coloque la funcion saludar
# en la url pondre un nombre aleatorio y se mostrara como saludar {nombre aleatorio}

#def saludar(request, nombre):
#    nombre_normalizado = nombre.capitalize()
#    if nombre == 'martin':
#     return HttpResponse(f" hola {nombre_normalizado} bienvenido de nuevo")
#    else:
#       return HttpResponse(f" hola {nombre_normalizado} #")


#def saludar(request, nombre):
#    nombre_normalizado = nombre.capitalize()
#    
#    if nombre.lower() == 'martin':
#        saludo = f"hola {nombre_normalizado}, bienvenido de nuevo"
#        clase_css = "especial"
#    else:
#        saludo = f"hola {nombre_normalizado}"
#        clase_css = "normal"
#
#    return render(request, 'saludo.html', {
#        'saludo': saludo,
#        'clase_css':clase_css  
#       })
#    
   
