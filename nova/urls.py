from rest_framework.routers import SimpleRouter

from .views import FlavorViewSet

router = SimpleRouter(trailing_slash=False)
router.register(r"v2.1/flavors", FlavorViewSet, basename="flavor")

urlpatterns = router.urls