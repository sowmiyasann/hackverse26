
from django.shortcuts import render
from .models import Registration


def register(request):
    if request.method == 'POST':
        Registration.objects.create(
            team_name=request.POST.get('team_name'),
            project_domain=request.POST.get('project_domain'),
            abstract_link=request.POST.get('abstract_link'),
            leader_name=request.POST.get('leader_name'),
            leader_email=request.POST.get('leader_email'),
            leader_id=request.POST.get('leader_id'),
            leader_phone=request.POST.get('leader_phone'),

            member1_name=request.POST.get('member1_name'),
            member1_email=request.POST.get('member1_email'),
            member1_id=request.POST.get('member1_id'),

            member2_name=request.POST.get('member2_name', ''),
            member2_email=request.POST.get('member2_email', ''),
            member2_id=request.POST.get('member2_id', ''),

            member3_name=request.POST.get('member3_name', ''),
            member3_email=request.POST.get('member3_email', ''),
            member3_id=request.POST.get('member3_id', ''),
        )

        return render(request, 'registrations/success.html')

    return render(request, 'registrations/index.html')
