from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth.models import User
from .serializer import UserSerializer
from rest_framework.permissions import AllowAny
from rest_framework.authtoken.models import Token


class UserRegistration(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        

        if serializer.is_valid():
            user = User.objects.create_user(
                username=serializer.validated_data['username'],
                email=serializer.validated_data.get('email', ''),
                password=serializer.validated_data['password']
            )

            token = Token.objects.create(user=user)

            return Response({
                "message": "User created",
                "token": token.key
            })

        return Response(serializer.errors, status=400)