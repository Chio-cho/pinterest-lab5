from django.shortcuts import render

def index_page(request):
    context = {
        "goods": [
            {"section": "beauty", "label": "Девушка",  "img": "cards/1.png", "sale": True},
            {"section": "gifts",  "label": "hello 18", "img": "cards/2.png", "sale": False},
            {"section": "flowers","label": "Цветочки", "img": "cards/3.png", "sale": False},
            {"section": "decor",  "label": "Котики",   "img": "cards/4.png", "sale": False},
        ]
    }
    return render(request, "card_list.html", context)