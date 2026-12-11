from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db import models  # <-- нужно для models.F
from .models import (
    Partner, Zayavka, Material, Sotrudnik,
    StatusZayavki, PlanProizvodstva,
)

@login_required
def home(request):
    # --- Быстрая статистика ---
    aktivnye_zayavki = Zayavka.objects.exclude(
        kod_statusa__naimenovanie_statusa__in=['Выполнена', 'Отменена']
    ).count()

    materialy_nizhe_normy = Material.objects.filter(
        tekushiy_ostatok__lt=models.F('minimalniy_ostatok')
    ).count()

    sotrudnikov_v_cehu = Sotrudnik.objects.filter(
        kod_otdela__naimenovanie_otdela__icontains='цех',
        status='Активен',
    ).count()

    partnerov_v_baze = Partner.objects.count()

    # --- Последние 5 заявок ---
    poslednie_zayavki = (
        Zayavka.objects
        .select_related('kod_partnera', 'kod_statusa', 'kod_sotrudnika')
        .order_by('-data_zayavki')[:5]
    )

    # --- Материалы, требующие внимания ---
    materialy_vnimanie = (
        Material.objects
        .filter(tekushiy_ostatok__lt=models.F('minimalniy_ostatok'))
        .select_related('kod_edinicy', 'kod_postavshika')[:5]
    )

    context = {
        'user_fio': request.user.get_full_name() or request.user.username,
        'aktivnye_zayavki': aktivnye_zayavki,
        'materialy_nizhe_normy': materialy_nizhe_normy,
        'sotrudnikov_v_cehu': sotrudnikov_v_cehu,
        'partnerov_v_baze': partnerov_v_baze,
        'poslednie_zayavki': poslednie_zayavki,
        'materialy_vnimanie': materialy_vnimanie,
    }
    return render(request, 'PV/home.html', context)