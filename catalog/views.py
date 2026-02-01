from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    """Контроллер для главной страницы"""
    context = {
        'title': 'Skystore - Главная'
    }
    return render(request, 'catalog/home.html', context)


def contacts(request):
    """Контроллер для страницы контактов"""
    if request.method == 'POST':
        # Обработка формы (дополнительное задание)
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        message = request.POST.get('message')

        # Здесь можно добавить логику сохранения данных
        print(f"Получены данные: {name}, {phone}, {message}")

        context = {
            'title': 'Skystore - Контакты',
            'success_message': 'Сообщение отправлено успешно!'
        }
    else:
        context = {
            'title': 'Skystore - Контакты'
        }

    return render(request, 'catalog/contacts.html', context)
