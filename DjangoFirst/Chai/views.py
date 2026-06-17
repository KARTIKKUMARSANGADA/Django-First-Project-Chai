from .models import store

from django.shortcuts import render, get_object_or_404

from .forms import ChaiVarietyForm

from .models import ChaiVariety

# Create your views here.
def all_chai(request):
    chais = ChaiVariety.objects.all()
    return render(request, 'Chai/all_chai.html', {'chais': chais})

def chai_detail(request, chai_id):
    chai = get_object_or_404(ChaiVariety, pk=chai_id)
    return render(request, 'Chai/chai_detail.html', {'chai': chai})

def chai_store_view(request):
    stores = None
    if request.method == 'POST':
        form = ChaiVarietyForm(request.POST)
        if form.is_valid():
            chai_variety = form.cleaned_data['chai_variety']
            stores = store.objects.filter(chai_varieties=chai_variety)
    else:
        form = ChaiVarietyForm()
    return render(request, 'Chai/chai_stores.html', {'stores': stores, 'form': form})