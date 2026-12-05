from petl import comparison, config, errors, io, transform, util
from petl.comparison import Comparable
from petl.errors import *
from petl.io import *
from petl.transform import *
from petl.util import *
from petl.version import version as __version__

# Historical alias: petl.base means petl.io.base (not petl.util.base).
base = io.base
