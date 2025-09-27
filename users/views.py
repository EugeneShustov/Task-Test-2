from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from users.serializers import Register, Profile, Delete

class Register(generics.CreateAPIView):
    serializer_class = Register
    permission_classes = [permissions.AllowAny]

class Profile(generics.RetrieveUpdateAPIView):
    serializer_class = Profile
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

class Delete(APIView):
    serializer_class = Delete
    permission_classes = [permissions.IsAuthenticated]

    def put(self, request):
        user = request.user
        serializer = self.serializer_class(user, data={"is_active": False}, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"detail": "Аккаунт заблокирован"}, status=status.HTTP_200_OK)


