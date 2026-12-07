# Copyright 2026 ビブリオブッコ合同会社
# SPDX-License-Identifier: Apache-2.0

"""template.html に字の表を埋め込んで index.html を作る。

使い方: python3 build.py <makoto の src/makoto/select/data のパス>
"""

import json, sys
from pathlib import Path
D = Path(sys.argv[1])
HERE = Path(__file__).parent
def rows(name):
    return [l.split("\t") for l in (D/name).read_text(encoding="utf-8").splitlines() if l and not l.startswith("#")]
data = {
    "joyo": (D/"joyo-2136.txt").read_text(encoding="utf-8").strip(),
    "jinmei": (D/"jinmeiyo-864.txt").read_text(encoding="utf-8").strip(),
    "hyogai": [[int(n), s, a] for n, s, a in rows("hyogai-jitai-1022.tsv")],
    "kanyo": [[int(n), s, k] for n, s, k in rows("kanyo-jitai-22.tsv")],
    "gai": [[o, s, int(n)] for o, s, n in rows("jitaihyo-gai-jitai.tsv")],
}
assert len(data["joyo"]) == 2136 and len(data["jinmei"]) == 864 and len(data["hyogai"]) == 1022 and len(data["kanyo"]) == 22
html = (HERE / "template.html").read_text(encoding="utf-8").replace("/*DATA*/", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
(HERE / "index.html").write_text(html, encoding="utf-8")
print(len(html))
