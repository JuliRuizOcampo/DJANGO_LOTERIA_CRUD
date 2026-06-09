from django.shortcuts import render, redirect, get_object_or_404
from .forms import RegistroLoteriaForm
from .models import RegistroLoteria


def lista_numeros(request):
    """Lista todos los registros de lotería."""
    registros = RegistroLoteria.objects.order_by('-fecha', 'numero')
    return render(request, 'loteria/lista.html', {'registros': registros})


def registrar_numero(request):
    """Crea un nuevo registro de lotería."""
    if request.method == 'POST':
        form = RegistroLoteriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('loteria:registro_exitoso')
    else:
        form = RegistroLoteriaForm()

    return render(request, 'loteria/registro.html', {
        'form': form,
        'titulo': 'Registrar número de lotería',
    })


def detalle_numero(request, pk):
    """Muestra los datos de un registro específico."""
    registro = get_object_or_404(RegistroLoteria, pk=pk)
    return render(request, 'loteria/detalle.html', {'registro': registro})


def editar_numero(request, pk):
    """Edita un registro existente."""
    registro = get_object_or_404(RegistroLoteria, pk=pk)
    if request.method == 'POST':
        form = RegistroLoteriaForm(request.POST, instance=registro)
        if form.is_valid():
            form.save()
            return redirect('loteria:lista')
    else:
        form = RegistroLoteriaForm(instance=registro)

    return render(request, 'loteria/registro.html', {
        'form': form,
        'titulo': 'Editar número de lotería',
        'registro': registro,
    })


def eliminar_numero(request, pk):
    """Elimina un registro después de confirmación."""
    registro = get_object_or_404(RegistroLoteria, pk=pk)
    if request.method == 'POST':
        registro.delete()
        return redirect('loteria:lista')

    return render(request, 'loteria/eliminar_confirm.html', {'registro': registro})


def registro_exitoso(request):
    """Vista simple que confirma que el registro fue exitoso."""
    return render(request, 'loteria/exito.html')
