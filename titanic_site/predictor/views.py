from django.shortcuts import render

from .forms import PassengerForm
from .ml.model import predict_survival


def predict_view(request):
    context = {"result": None}

    if request.method == "POST":
        form = PassengerForm(request.POST)
        if form.is_valid():
            context["result"] = predict_survival(form.cleaned_data)
    else:
        form = PassengerForm()

    context["form"] = form
    return render(request, "predictor/predict.html", context)
