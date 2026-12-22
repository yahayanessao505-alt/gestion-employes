from django.shortcuts import render , redirect, get_object_or_404
from .models import Employe
from .forms import EmployeForm

# Create your views here.
def liste(request):
    employes = Employe.objects.all()
    return render(request , 'employes/liste.html' , {'employes' : employes})

def ajouter(request):
    if request.method == 'POST':
        form = EmployeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = EmployeForm()
    return render(request, 'employes/formulaire.html', {'form': form})

def modifier(request, id):
    employe = get_object_or_404(Employe, id=id)
    if request.method == 'POST':
        form = EmployeForm(request.POST, instance=employe)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = EmployeForm(instance=employe)
    return render(request, 'employes/formulaire.html', {'form': form})


def supprimer(request, id):
    employe = get_object_or_404(Employe, id=id)
    if request.method == 'POST':
        employe.delete()
        return redirect('/')
    return render(request, 'employes/confirmer.html', {'employe': employe})