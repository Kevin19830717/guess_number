from django.shortcuts import render, redirect
from django.db import connection
from django import forms
from app01.models import guess_number
import random


class GuessModelForm(forms.ModelForm):
    class Meta:
        model = guess_number
        fields = ['user_number', 'number_a', 'number_b']


def generate_answer():
    digits = list('0123456789')
    while True:
        random.shuffle(digits)
        num = ''.join(digits[:4])
        if num[0] != '0': return num


def guess(request):

    if request.method == 'POST' and 'restart' in request.POST:
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM app01_guess_number")
        request.session.pop('target', None)
        return redirect('/guess/')

    target = request.session.get('target') or generate_answer()
    request.session['target'] = target

    if request.method == 'POST':
        print(target)
        number = request.POST.get("number", "").strip()
        if len(number) == 4 and number.isdigit() and len(set(number)) == 4:
            a = len(set(target) & set(number))
            b = sum(1 for i, j in zip(target, number) if i == j)
            guess_number.objects.create(user_number=number, number_a=a, number_b=b)
            if a == 4 and b == 4:
                d_list = list(guess_number.objects.all())
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM app01_guess_number")
                return render(request, 'guess.html', {
                    'd_list': d_list,
                    'show_victory': True,
                    'cursor_pos': '50% 50%'
                })

    return render(request, 'guess.html', {'d_list': guess_number.objects.all()})

def begin(request):
    return render(request, 'begin.html')

#微信小程序部分##################

from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.views.decorators.csrf import csrf_exempt
import json


@api_view(['POST'])
@csrf_exempt
def api_guess(request):
    target = request.session.get('target') or generate_answer()
    request.session['target'] = target

    data = json.loads(request.body)
    number = data.get('number', '')

    # 验证逻辑保持不变
    a = len(set(target) & set(number))
    b = sum(1 for i, j in zip(target, number) if i == j)

    # 保存记录
    guess_number.objects.create(user_number=number, number_a=a, number_b=b)

    return Response({
        'a': a,
        'b': b,
        'is_victory': (a == 4 and b == 4),
        'history': list(guess_number.objects.values())
    })


@api_view(['POST'])
@csrf_exempt
def restart(request):
    request.session.pop('target', None)
    guess_number.objects.all().delete()
    return Response({'status': 'success'})
