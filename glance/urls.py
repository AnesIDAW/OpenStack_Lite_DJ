from rest_framework.routers import SimpleRouter

from .views import ImageViewSet

router = SimpleRouter(trailing_slash=False)
router.register(r"v2/images", ImageViewSet, basename="image")

urlpatterns = router.urls