# seu_app/views.py

from django.shortcuts import render, redirect, get_object_or_404
from .models import Produto
from .forms import ProdutoForm

# View de leitura (READ) e criação (CREATE)
def produto_list(request):
    produtos = Produto.objects.all()
    form = ProdutoForm()
    if request.method == 'POST':
        form = ProdutoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('produto_list')
    return render(request, 'produtos/list.html', {'produtos': produtos, 'form': form})

# View para editar (UPDATE) um produto
def produto_update(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    form = ProdutoForm(instance=produto)
    if request.method == 'POST':
        form = ProdutoForm(request.POST, request.FILES, instance=produto)
        if form.is_valid():
            form.save()
            return redirect('produto_list')
    return render(request, 'produtos/form.html', {'form': form, 'produto': produto})

# View para deletar (DELETE) um produto
def produto_delete(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    if request.method == 'POST':
        # O django-storages deleta o arquivo do S3 automaticamente
        produto.delete() 
        return redirect('produto_list')
    return render(request, 'produtos/confirm_delete.html', {'produto': produto})