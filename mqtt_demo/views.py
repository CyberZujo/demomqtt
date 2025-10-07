from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def mqtt_publish_get(request):
    topic = request.GET.get('topic', 'test/topic')
    message = request.GET.get('message', 'Hello from Django GET!')

    try:
        return Response({"status": "success", "topic": topic, "message": message})
    except Exception as e:
        return Response({"status": "error", "detail": str(e)}, status=500)
