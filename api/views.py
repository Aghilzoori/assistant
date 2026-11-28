from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from home.models import Profile
from .serializers import ProfileSerializers
from chatbot.views import ChatView
from chatbot.models import Messages

@api_view(['GET'])
def api_test(request):
    data = [
        {'GTE': "api/user"},
    ]
    return Response(data)

@api_view(["GET"])
def user(request):
    user = request.user.profile
    user_info = Profile.objects.get(id=user.id)
    data = ProfileSerializers(user_info)
    return Response(data.data)

@api_view(["POST"])
def chat(request, pk=None):

    profile = request.user.profile

    text, model, stream = request.data.get("text"), request.data('model'), request.data.get("stream")

    creat_chat = ChatView._get_or_create_chat(profile=profile, pk=pk, text=text)

    Messages.objects.create(chat=chat, role="user", text=text)




# Create your views here.
