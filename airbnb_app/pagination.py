from rest_framework. pagination import PageNumberPagination

class PropertyPageNumber(PageNumberPagination):
    page_size = 3

class BookPageNumber(PageNumberPagination):
    page_size = 3