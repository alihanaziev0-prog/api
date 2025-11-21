from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from .models import Zam
from .serializers import ZamSerializer

# /api/zam/   — просмотр всех и добавление новой
@api_view(['GET', 'POST'])
def zam_list(request):
    if request.method == 'GET':
        tasks = Zam.objects.all()
        serializer = ZamSerializer(tasks, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = ZamSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# /api/zam/<id>/  — просмотр одной задачи
@api_view(['GET'])
def zam_detail(request, pk):
    try:
        task = Zam.objects.get(pk=pk)
    except Zam.DoesNotExist:
        return Response({"error": "Not found"}, status=404)

    serializer = ZamSerializer(task)
    return Response(serializer.data)


# /api/zam/delete/<id>/   — удалить задачу
@api_view(['DELETE'])
def zam_delete(request, pk):
    try:
        task = Zam.objects.get(pk=pk)
    except Zam.DoesNotExist:
        return Response({"error": "Not found"}, status=404)

    task.delete()
    return Response({"message": "Deleted"})
# Create your views here.
