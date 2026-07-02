from django.shortcuts import render

def home(request):
    result = None
    error = None

    if request.method == "POST":
        num1 = float(request.POST.get('num1'))
        num2 = float(request.POST.get('num2'))
        operator = request.POST.get('operator')

        if operator == '+':
            result = num1 + num2

        elif operator == '-':
            result = num1 - num2

        elif operator == '*':
            result = num1 * num2

        elif operator == '/':
            if num2 == 0:
                error = "Division by zero is not allowed"
            else:
                result = num1 / num2

    return render(request, 'pages/home.html', {
        'result': result,
        'error': error
    })
