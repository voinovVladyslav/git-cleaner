from typing import Callable

from app.models import Branch

type BranchParser = Callable[[], list[Branch]]

