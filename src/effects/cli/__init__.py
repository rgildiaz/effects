import logging

from .args import get_args

log = logging.getLogger(__name__)


def run() -> None:
    log.debug("initialized cli")
    args = get_args()
    args.func(args)
