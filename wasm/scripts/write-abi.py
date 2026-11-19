"""Give wasm64 plugins their ABI metadata and Preview 3 adapter."""
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, sys.argv[1])
from wasm import VALUES
from bridge import build

# LLVM's standardized exception runtime exposes exnref in its signatures.
# It stays an opaque reference; only i64 values need JS/BigInt conversion.
VALUES[0x69] = "exnref"
output = Path(sys.argv[3])
with TemporaryDirectory() as directory:
    plugin = Path(directory) / output.name
    build(sys.argv[2], plugin, browser=True)
    shutil.copyfile(plugin, output)
