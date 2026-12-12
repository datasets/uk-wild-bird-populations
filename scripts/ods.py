"""Minimal ODS reader (stdlib only): returns {sheet name: [rows of cell strings]}."""
import zipfile
import xml.etree.ElementTree as ET

NS = {
    "table": "urn:oasis:names:tc:opendocument:xmlns:table:1.0",
    "text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0",
    "office": "urn:oasis:names:tc:opendocument:xmlns:office:1.0",
}
T = "{%s}" % NS["table"]
O = "{%s}" % NS["office"]


def cell_value(c):
    v = c.get(O + "value")
    if v is not None:
        return v
    return "\n".join("".join(p.itertext()) for p in c.findall("text:p", NS))


def read_ods(path):
    root = ET.fromstring(zipfile.ZipFile(path).read("content.xml"))
    out = {}
    for t in root.iter(T + "table"):
        rows = []
        for r in t.iter(T + "table-row"):
            rrep = int(r.get(T + "number-rows-repeated", "1"))
            cells = []
            for c in r:
                if c.tag not in (T + "table-cell", T + "covered-table-cell"):
                    continue
                rep = int(c.get(T + "number-columns-repeated", "1"))
                cells.extend([cell_value(c)] * min(rep, 200))
            while cells and cells[-1] == "":
                cells.pop()
            for _ in range(min(rrep, 5) if cells else 1):
                rows.append(cells)
        while rows and not rows[-1]:
            rows.pop()
        out[t.get(T + "name")] = rows
    return out
