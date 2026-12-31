from splent_framework.repositories.BaseRepository import BaseRepository
from sqlalchemy import func

from splent_io.splent_feature_dataset.access import DatasetAccessPolicy
from splent_io.splent_feature_dataset.models import DataSet
from splent_io.splent_feature_hubfile.models import Hubfile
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

    def count_in(self, dataset_ids: list[int]) -> int:
        return (
            self.session.query(func.count(self.model.id))
            .filter(self._in(dataset_ids))
            .scalar()
            or 0
        )

    def datasets_with_most(self, dataset_ids: list[int], limit: int) -> list[tuple]:
        """``(dataset, its number of models)`` among some, the most first."""
        count = func.count(self.model.id)
        return (
            self.session.query(DataSet, count)
            .join(self.model, self.model.dataset_id == DataSet.id)
            .filter(self._in(dataset_ids))
            .group_by(DataSet.id)
            .order_by(count.desc(), DataSet.id.desc())
            .limit(limit)
            .all()
        )

    def _in(self, dataset_ids: list[int]):
        return self.model.dataset_id.in_(dataset_ids or [-1])


class ModelFileRepository(BaseRepository):
    """hubfile's files, as the UVL layer needs them."""

    def __init__(self):
        super().__init__(Hubfile)

    def by_size(self, dataset_id: int | None = None) -> list[Hubfile]:
        """Those of a dataset, or all of them, the smallest first."""
        query = self.model.query
        if dataset_id is not None:
            query = query.filter(self.model.dataset_id == dataset_id)
        return query.order_by(self.model.size, self.model.id).all()
