from splent_framework.repositories.BaseRepository import BaseRepository
from sqlalchemy import func

from splent_io.splent_feature_dataset.access import DatasetAccessPolicy
from splent_io.splent_feature_dataset.models import DataSet
from splent_io.splent_feature_uvl.models import FeatureModel


class FeatureModelRepository(BaseRepository):
    def __init__(self):
        super().__init__(FeatureModel)

    def count_feature_models(self) -> int:
        return (
            self.session.query(func.count(self.model.id))
            .join(DataSet, self.model.dataset_id == DataSet.id)
            # The feature models of public datasets (dataset's access policy).
            .filter(DatasetAccessPolicy.public_clause())
            .scalar()
            or 0
        )

    def count_by_dataset(self, dataset_id: int) -> int:
        return (
            self.session.query(func.count(self.model.id))
            .filter(self.model.dataset_id == dataset_id)
            .scalar()
            or 0
        )
