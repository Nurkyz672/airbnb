from .models import (City,Rules,
                     Property,Booking,Review)
from modeltranslation.translator import TranslationOptions,register



@register(City)
class GenreTranslationOptions(TranslationOptions):
    fields = ('city_name',)


@register(Rules)
class CountryTranslationOptions(TranslationOptions):
    fields = ('rules_name',)


@register(Property)
class DirectorTranslationOptions(TranslationOptions):
    fields = ('descriptions','address','owner')


@register(Booking)
class ActorTranslationOptions(TranslationOptions):
    fields = ('property','status')


@register(Review)
class MovieTranslationOptions(TranslationOptions):
    fields = ('property','comment')







