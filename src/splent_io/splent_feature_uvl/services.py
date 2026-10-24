from splent_io.splent_feature_uvl.repositories import UvlRepository
from splent_framework.services.BaseService import BaseService


class UvlService(BaseService):
    def __init__(self):
        super().__init__(UvlRepository())
