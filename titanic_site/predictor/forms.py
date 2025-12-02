from django import forms


class PassengerForm(forms.Form):
    """Collects raw passenger attributes for prediction."""

    PCLASS_CHOICES = (
        (1, "1st Class"),
        (2, "2nd Class"),
        (3, "3rd Class"),
    )

    SEX_CHOICES = (
        ("male", "Male"),
        ("female", "Female"),
    )

    pclass = forms.ChoiceField(
        choices=PCLASS_CHOICES,
        label="Passenger Class",
        help_text="1 = upper class, 2 = middle class, 3 = lower class ticket.",
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    sex = forms.ChoiceField(
        choices=SEX_CHOICES,
        label="Sex",
       # help_text="Select the biological sex recorded on the manifest.",
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    age = forms.IntegerField(
        min_value=0,
        max_value=120,
        label="Age",
        help_text="Enter age as a whole number (0-120 years).",
        widget=forms.NumberInput(attrs={"class": "form-control", "step": "1", "max": "120"}),
    )
    sibsp = forms.IntegerField(
        min_value=0,
        max_value=10,
        label="Siblings/Spouses Aboard",
        help_text="Number of siblings or spouses traveling with this passenger (0 if alone). Maximum: 10.",
        widget=forms.NumberInput(attrs={"class": "form-control", "max": "10"}),
    )
    parch = forms.IntegerField(
        min_value=0,
        max_value=10,
        label="Parents/Children Aboard",
        help_text="Parents or minor children traveling with this passenger (0 if none). Maximum: 10.",
        widget=forms.NumberInput(attrs={"class": "form-control", "max": "10"}),
    )
    fare = forms.FloatField(
        min_value=0,
        max_value=1000,
        label="Ticket Fare",
        help_text="Ticket price in British pounds (£). Typical range: £7-£512 for 3rd to 1st class. Maximum: £1000.",
        widget=forms.NumberInput(attrs={"class": "form-control", "step": "0.01", "max": "1000"}),
    )

