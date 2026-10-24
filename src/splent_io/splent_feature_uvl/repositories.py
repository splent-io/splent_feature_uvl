from splent_io.splent_feature_uvl.models import Uvl
from splent_framework.repositories.BaseRepository import BaseRepository


class UvlRepository(BaseRepository):
    def __init__(self):
        super().__init__(Uvl)
