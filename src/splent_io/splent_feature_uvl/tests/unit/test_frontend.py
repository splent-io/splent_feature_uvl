"""uvl-parser is an npm dependency the bundle ships (SD-01), and what the
feature still vendors is declared, with its licence and its hash.

uvl-parser and antlr4 were copies in assets/vendor/npm, resolved by the
legacy webpack.config.js.
"""

import hashlib
import json
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[2]
ROOT = PACKAGE.parents[2]
FRONTEND = json.loads((ROOT / "frontend" / "package.json").read_text())


def test_uvl_parser_is_a_dependency_of_frontend_and_nothing_of_npm_is_vendored():
    assert FRONTEND["dependencies"] == {"uvl-parser": "0.5.0"}
    assert not (PACKAGE / "assets" / "vendor" / "npm").exists()
    assert not (PACKAGE / "assets" / "js" / "webpack.config.js").exists()


def test_the_licence_texts_npm_does_not_carry_are_kept():
    for package, relative in FRONTEND["splent"]["licenseTexts"].items():
        assert (ROOT / "frontend" / relative).read_text().strip(), package


def test_uvlhighlight_is_declared_with_the_hash_of_what_ships():
    (vendored,) = FRONTEND["splent"]["vendored"]
    path = PACKAGE / "assets" / vendored["path"]
    assert vendored["license"] == "LPPL-1.3c"
    assert hashlib.sha256(path.read_bytes()).hexdigest() == vendored["sha256"]


def test_the_workbench_mode_consumes_hubfile_s_codemirror():
    assert FRONTEND["splent"]["consumes"] == {
        "CodeMirror": {"feature": "hubfile", "range": "^5.65.16"}
    }
