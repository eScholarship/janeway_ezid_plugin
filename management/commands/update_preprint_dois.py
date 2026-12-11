"""
Janeway Management command to update preprint doi metadata
"""

from utils.logger import get_logger
logger = get_logger(__name__)
from datetime import timedelta
from django.utils import timezone

from django.core.management.base import BaseCommand
from repository.models import Preprint, STAGE_PREPRINT_PUBLISHED

from plugins.ezid.logic import update_preprint_doi


class Command(BaseCommand):
    """Update DOI metadata for published preprints"""
    help = "Update DOI metadata for published preprints"

    def handle(self, *args, **options):
        updated_preprints = Preprint.objects.exclude(preprint_doi=None)\
                                            .filter(
                                                stage=STAGE_PREPRINT_PUBLISHED,
                                                date_updated__gte=(timezone.now() - timedelta(hours=24))
                                            )
        for preprint in updated_preprints:
            enabled, success, msg = update_preprint_doi(preprint)

            if not enabled:
                logger.warning(msg)
            elif not success:
                logger.error(msg)
            else:
                logger.info(f"DOI updated with EZID for {preprint}")
