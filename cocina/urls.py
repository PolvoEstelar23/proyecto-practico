from rest_framework.routers import DefaultRouter

from .views import (
    CategoriaViewSet,
    RecetaViewSet,
    IngredienteViewSet
)

router = DefaultRouter()

router.register(
    r'categorias',
    CategoriaViewSet
)

router.register(
    r'recetas',
    RecetaViewSet
)

router.register(
    r'ingredientes',
    IngredienteViewSet
)

urlpatterns = router.urls