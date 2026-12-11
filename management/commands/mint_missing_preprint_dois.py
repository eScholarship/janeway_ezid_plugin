"""
Janeway Management command for minting missing DOIs for published preprints 
"""

from utils.logger import get_logger
logger = get_logger(__name__)

from django.core.management.base import BaseCommand
from repository.models import Preprint, STAGE_PREPRINT_PUBLISHED

from plugins.ezid.logic import mint_preprint_doi


class Command(BaseCommand):
    """Mint missing DOIs for published preprints"""
    help = "Mint missing DOIs for published preprints"

    def handle(self, *args, **options):

        for preprint in Preprint.objects.filter(preprint_doi=None, stage=STAGE_PREPRINT_PUBLISHED): # add date_published?
            enabled, success, msg = mint_preprint_doi(preprint)

            if not enabled:
                logger.warning(msg)
            elif not success:
                logger.error(msg)
            else:
                logger.info(f"DOI minted with EZID for {preprint}")
