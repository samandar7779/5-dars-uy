from rest_framework.generics import ListAPIView, RetrieveUpdateDestroyAPIView


from .models import Cars, CarBrand

from .serializers import CarsSerializers, CarBrandSerializers


class CarBrandApiView(ListAPIView):
    queryset = CarBrand.objects.all()
    serializer_class = CarBrandSerializers


class CarsApiView(ListAPIView):
    serializer_class = CarsSerializers

    def get_queryset(self):
        brand_id = self.kwargs.get('brand_id')
        if brand_id:
            return Cars.objects.filter(brand_id=brand_id)
        return Cars.objects.all()


class CarsDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = Cars.objects.all()
    serializer_class = CarsSerializers


class CarBrandDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = CarBrand.objects.all()
    serializer_class = CarBrandSerializers
