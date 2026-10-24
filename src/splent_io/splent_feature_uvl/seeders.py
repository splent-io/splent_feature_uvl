import logging
import os

from flask import current_app
from splent_framework.seeders.BaseSeeder import BaseSeeder
from splent_framework.services.service_locator import service_proxy

from splent_io.splent_feature_dataset.models import DataSet, DSMetaData

logger = logging.getLogger(__name__)

UVL_EXAMPLES = os.path.join(os.path.dirname(__file__), "uvl_examples")


class UVLSeeder(BaseSeeder):
    """uvlhub's twelve sample UVL models, three per sample dataset, and what
    follows from them, in this order:

    1. each model stored as an upload stores one (HubfileService.store_file),
       under its key and with its checksum, which gives it its feature model
       (the uvl type's handler): uvlhub seeded "checksum1" and the like;
    2. a feature model for any UVL model of the sample datasets that has
       none, one stored before this feature was installed;
    3. the Glencoe, DIMACS and SPLOT files of every model: in uvlhub the
       worker made them from the queue as the files were seeded, and here
       the seeding process does, before it exits;
    4. explore's index, when the product has explore, which may have seeded
       its index before the models were there.

    The datasets come from the dataset feature's seeder.
    """

    def run(self):
        from splent_io.splent_feature_uvl.services import (
            FeatureModelService,
            FlamapyService,
        )

        datasets = (
            DataSet.query.join(DSMetaData)
            .filter(DSMetaData.dataset_doi.like("10.1234/dataset%"))
            .order_by(DataSet.id)
            .all()
        )
        if not datasets:
            raise Exception("Sample datasets not found. Please seed datasets first.")

        current_app.config["HUBFILE_TASKS_MODE"] = "sync"
        hubfiles = service_proxy("HubfileService")
        for i in range(12):
            dataset = datasets[(i // 3) % len(datasets)]
            hubfiles.store_file(
                dataset.id, os.path.join(UVL_EXAMPLES, f"file{i + 1}.uvl")
            )
        self.db.session.commit()

        service = FeatureModelService()
        for dataset in datasets:
            service.group_loose_files(dataset)

        FlamapyService().enqueue_missing_format_transforms()
        self._reindex()

    @staticmethod
    def _reindex():
        try:
            search = service_proxy("UvlhubSearchService")
            search.reindex_all()
        except KeyError:
            return  # no explore in the product
        except Exception as exc:  # no Elasticsearch: the rest of the seed stands
            logger.warning("Search index not seeded: %s", exc)
