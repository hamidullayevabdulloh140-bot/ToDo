from django.shortcuts import render, redirect, get_object_or_404

from .models import Todo

def home_view(request):
    data = Todo.objects.all()
    return render(request, 'index.html')


def create_view(request):
    if request.method == "POST":
        title = request.POST.get('title')
        desc = request.POST.get('desc')
        status = request.POST.get('status')
        

        Todo.objects.create(
            title=title,
            desc=desc,
            status=status
        )

        return redirect('home')
    return render(request, 'create.html')


def delete_view(request, id):
    todo = get_object_or_404(Todo, id=id)
    
    if request.method == "POST":
        todo.delete()
        return redirect('home')
    
    return render(request, 'delete.html', {'todo': todo})



def detail_view(request):
    return render(request, 'detail.html')