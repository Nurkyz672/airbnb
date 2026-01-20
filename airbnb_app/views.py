from rest_framework import viewsets, generics, status,permissions
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken
from .permissions import CheckRolePermission,CreateHotelPermission

from .models import UserProfile, Property, PropertyImg, Rules, Review, City, Booking
from .serializers import (
    UserProfileListSerializer,
    UserProfileDetailSerializer,
    CitySerializer,
    PropertyListSerializer,
    PropertyDetailSerializer,
    RulesSerializer,
    ReviewSerializer,
    ReviewCreateSerializer,
    BookingSerializer,
    UserRegisterSerializer,
    UserLoginSerializer,
    PropertyCreateSerializer
)


class UserRegisterView(generics.CreateAPIView):
    serializer_class = UserRegisterSerializer


class UserLoginView(TokenObtainPairView):
    serializer_class = UserLoginSerializer


class LogoutView(generics.GenericAPIView):
    def post(self, request):
        try:
            token = RefreshToken(request.data.get("refresh"))
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)




class UserProfileListAPIView(generics.ListAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileListSerializer

    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)

class UserProfileDetailAPIView(generics.RetrieveAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileDetailSerializer

    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)


class PropertyListAPIView(generics.ListAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ['title', 'address', 'property_type']


class PropertyCreateView(generics.CreateAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyCreateSerializer
    permission_classes = [CreateHotelPermission]

    def get_queryset(self):
        return Property.objects.filter(host=self.request.user)


class PropertyDetailAPIView(generics.RetrieveAPIView):
    queryset = Property.objects.select_related('city').prefetch_related(
        'propertyimg_set',
        'review_set',
        'rules',
        'city__city_property',
        'city__city_property__propertyimg_set'
    )
    serializer_class = PropertyDetailSerializer


class CityViewSet(viewsets.ModelViewSet):
    queryset = City.objects.all()
    serializer_class = CitySerializer


class RulesViewSet(viewsets.ModelViewSet):
    queryset = Rules.objects.all()
    serializer_class = RulesSerializer

class ReviewView(generics.CreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewCreateSerializer
class ReviewEditView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewCreateSerializer
    permission_classes = [CheckRolePermission]

    def get_queryset(self):
        return Review.objects.filter(guest=self.request.user)


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [CheckRolePermission]

    def get_queryset(self):
        return Booking.objects.filter(guest=self.request.user)