from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework_simplejwt.tokens import RefreshToken
from .models import UserModel
from .serializers import UserRegisterSerializer


class APIViewTest(APIView):
    def get(self, request):
        token = request.headers.get('Authorization', None)
        if token is None:
            return Response({'error': 'Token not provided'}, status=400)
        token = token.split(' ')[1]  # Extract the token from the "Bearer <token>" format
        return Response({'token': token})

class ProtectedAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        return Response({'message':' Welcome'})

class RegisterUserAPIview(APIView):
    def post(self, request):
        serializer = UserRegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        token = RefreshToken.for_user(user)
        data = {
            'refresh': str(token),
            'access': str(token.access_token),
        }

        return Response({'message': 'User registered successfully', 'user': serializer.data, 'tokens': data})

class VeryProtectedAPIView(APIView):
    permission_classes = [IsAdminUser]
    def get(self, request):
        return Response({'message':'Hello all'})