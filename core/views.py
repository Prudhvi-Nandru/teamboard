from django.contrib.auth.models import User
from django.contrib.auth import authenticate

from django.db import transaction
from django.db.models import Q
from django.db.models import Count

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from rest_framework_simplejwt.tokens import RefreshToken

from .models import KBEntry
from .models import QueryLog

from .serializers import RegisterSerializer
from .serializers import LoginSerializer
from .serializers import KBEntrySerializer

from .permissions import IsAdminUser


class RegisterView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):

        serializer = RegisterSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        username = serializer.validated_data['username']
        password = serializer.validated_data['password']
        company_name = serializer.validated_data['company_name']
        email = serializer.validated_data['email']

        if User.objects.filter(username=username).exists():

            return Response(
                {
                    'error': 'Username already exists'
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        user = User.objects.create_user(
            username=username,
            password=password,
            email=email
        )

        company = user.company

        company.company_name = company_name

        company.save()

        refresh = RefreshToken.for_user(user)

        access_token = str(refresh.access_token)

        return Response(
            {
                'username': user.username,
                'company_name': company.company_name,
                'api_key': company.api_key,
                'access': access_token
            },
            status=status.HTTP_201_CREATED
        )


class LoginView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):

        serializer = LoginSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        username = serializer.validated_data['username']
        password = serializer.validated_data['password']

        user = authenticate(
            username=username,
            password=password
        )

        if not user:

            return Response(
                {
                    'error': 'Invalid username or password'
                },
                status=status.HTTP_401_UNAUTHORIZED
            )

        refresh = RefreshToken.for_user(user)

        access_token = str(refresh.access_token)

        company = user.company

        return Response(
            {
                'access': access_token,
                'company_name': company.company_name,
                'api_key': company.api_key
            },
            status=status.HTTP_200_OK
        )


class KBQueryView(APIView):

    def post(self, request):

        search_term = request.data.get('search')

        if not search_term or not search_term.strip():

            return Response(
                {
                    'error': 'Search field is required'
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        company = request.user.company

        with transaction.atomic():

            kb_entries = KBEntry.objects.filter(
                Q(question__icontains=search_term) |
                Q(answer__icontains=search_term)
            )

            result_count = kb_entries.count()

            QueryLog.objects.create(
                company=company,
                search_term=search_term,
                results_count=result_count
            )

        serializer = KBEntrySerializer(kb_entries, many=True)

        return Response(
            {
                'search': search_term,
                'count': result_count,
                'results': serializer.data
            },
            status=status.HTTP_200_OK
        )


class UsageSummaryView(APIView):

    permission_classes = [IsAdminUser]

    def get(self, request):

        total_queries = QueryLog.objects.aggregate(
            total=Count('id')
        )['total']

        active_companies = QueryLog.objects.values(
            'company'
        ).distinct().count()

        top_search_terms = QueryLog.objects.values(
            'search_term'
        ).annotate(
            count=Count('id')
        ).order_by('-count')[:5]

        return Response(
            {
                'total_queries': total_queries,
                'active_companies': active_companies,
                'top_search_terms': list(top_search_terms)
            },
            status=status.HTTP_200_OK
        )