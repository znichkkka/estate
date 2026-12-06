from django.db.models import QuerySet
from django.core.paginator import Paginator
from django.http import HttpRequest, HttpResponse
from django.http.response import Http404
from django.shortcuts import render, get_object_or_404

from .forms import PropertyFilterForm
from .models import Property, DealRequest


def property_list(request: HttpRequest) -> HttpResponse:
    properties: QuerySet[Property] = Property.objects.all()
    form = PropertyFilterForm(request.GET)
    if form.is_valid():
        data = form.cleaned_data
        if data['q']:
            properties = properties.filter(title__icontains=data['q'])
        if data['city']:
            properties = properties.filter(city=data['city'])
        if data['deal_type']:
            properties = properties.filter(deal_type=data['deal_type'])
    else:
        properties = properties.none()

    page_obj = Paginator(properties, 3).get_page(request.GET.get('page'))

    return render(
        request,
        'properties/property_list.html',
        context={'form': form, 'object_list': page_obj.object_list, 'page_obj': page_obj}
    )


def property_detail(request: HttpRequest, pk: int) -> HttpResponse:
    property: Property = get_object_or_404(Property, pk=pk)
    return render(request, 'properties/property_detail.html', context={'object': property})


def my_properties(request: HttpRequest) -> HttpResponse:
    ...


def property_create(request: HttpRequest) -> HttpResponse:
    ...


def property_edit(request: HttpRequest) -> HttpResponse:
    ...


def deal_request_create(request: HttpRequest, property_pk: int) -> HttpResponse:
    ...






