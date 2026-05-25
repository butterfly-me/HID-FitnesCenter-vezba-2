from django.shortcuts import render, redirect, get_object_or_404
from .models import Training  # 👈 Го внесуваме точниот модел
from .forms import TrainingForm  # 👈 Ја внесуваме формата со точната класа


# 1. Приказ на сите тренинзи (Почетна страница)
def index(request):
    # Ги земаме сите тренинзи од базата
    trainings = Training.objects.all()
    # Ги праќаме во HTML фајлот 'index.html'
    return render(request, 'index.html', {'trainings': trainings})


# 2. Додавање на нов тренинг преку формата
# def add(request):
#     if request.method == 'POST':
#         # Ако корисникот кликнал "Зачувај" (POST), ги земаме податоците и сликите (request.FILES)
#         form = TrainingForm(request.POST, request.FILES)
#         if form.is_valid():
#             # Зачувуваме привремено во меморија без да ја чепкаме базата уште
#             training = form.save(commit=False)
#             # Го врзуваме тренингот со најавениот корисник (бидејќи го исклучивме од формата)
#             training.user = request.user
#             # Сега зачувуваме трајно во базата
#             training.save()
#             # По успешно додавање, го враќаме корисникот на почетна
#             return redirect('index')
#     else:
#         # Ако корисникот само ја отворил страницата (GET), му даваме празна форма
#         form = TrainingForm()
#
#     return render(request, 'add.html', {'form': form})
def add(request):
    if request.method == 'POST':
        # Ги земаме внесените податоци и сликата од формата
        form = TrainingForm(request.POST, request.FILES)
        if form.is_valid():
            # Бидејќи нема user, формата директно ја зачувуваме во база со едноставно .save()
            form.save()
            # Веднаш го пренасочуваме корисникот на почетната страница каде што ќе се појави новиот тренинг
            return redirect('index')
    else:
        # Ако корисникот првпат ја отвара страницата, му даваме празна форма
        form = TrainingForm()

    return render(request, 'add.html', {'form': form})


# 3. Детали за еден специфичен тренинг
def details(request, id):
    # Го бараме тренингот по неговото ID. Ако не постои, Django ќе исфрли 404 грешка
    training = get_object_or_404(Training, id=id)
    # Го праќаме во HTML фајлот 'details.html'
    return render(request, 'details.html', {'training': training})