from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .models import Phone
from rest_framework.exceptions import ValidationError



@api_view(['GET'])
def list_phone(request):
    phones = Phone.objects.all()

    data = [ {'name' : phone.name, 'desc': phone.desc, 'model': phone.model, 'color': phone.color}  for phone in phones]

    return Response({
        'count': phones.count(),
        'msg': 'list',
        'status': status.HTTP_200_OK,
        'data': data
    })


@api_view(['GET'])
def detail_phone(request, pk):
    phone = Phone.objects.filter(pk = pk).first()


    if not phone:
        raise ValidationError(detail={'msg': 'Phone not found','status' : status.HTTP_400_BAD_REQUEST})


    return Response({
        
        'msg': 'detail',
        'status': status.HTTP_200_OK,
        'data': {'name' : phone.name, 'desc': phone.desc, 'model': phone.model, 'color': phone.color} 
    })
# Create your views here.

@api_view(['POST'])
def created_phone(request):

    phone = Phone.objects.create(**request.data)


    return Response({
        
        'msg': 'created',
        'status': status.HTTP_201_CREATED,
        'data': {'name' : phone.name, 'desc': phone.desc, 'model': phone.model, 'color': phone.color} 
    })
# Create your views here.
@api_view(['PATCH'])
def update_phone(request,pk):
    phone = Phone.objects.filter(pk = pk).first()


    if not phone:
        raise ValidationError(detail={'msg': 'Phone not found','status' : status.HTTP_400_BAD_REQUEST})
    
    name = request.data.get('name')
    if name:
        phone.name = name
    
    desc = request.data.get('desc')
    if desc:
        phone.desc = desc

    model = request.data.get('model')
    if model:
        phone.model = model 
    color = request.data.get('color')
    if color:
        phone.color = color

    phone.save()


    return Response({
        
        'msg': 'Update',
        'status': status.HTTP_200_OK,
        'data': {'name' : phone.name, 'desc': phone.desc, 'model': phone.model, 'color': phone.color} 
    })


@api_view(['DELETE'])
def delete_phone(request, pk):
    try:
        phone = Phone.objects.get(pk=pk)


    except Phone.DoesNotExist:
        return Response({
            'msg': 'Phone not found',
            'status': status.HTTP_404_NOT_FOUND
        }, status=status.HTTP_404_NOT_FOUND)

    phone.delete()

    return Response({
        'msg': 'Phone deleted successfully',
        'status': status.HTTP_200_OK
    }, status=status.HTTP_200_OK)