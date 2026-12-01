import json
from pathlib import Path
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt


import hashlib


def assign_mssv_to_case(student_id, cases):
    """Map any MSSV deterministically to an EXISTING case ID in public_cases.json.

    - Existing example/case IDs keep their original data (no reassignment).
    - Numeric MSSV m absent from cases -> sorted_case_ids[m % k], k=len(cases).
    - Alphanumeric IDs -> stable SHA-256 index modulo k (not Python hash()).
    - This never modifies JSON or generates a new case.
    """
    sid = str(student_id).strip()
    if not sid:
        raise ValueError("MSSV không được để trống")
    if not cases:
        raise ValueError("Không có bộ dữ liệu nào trong public_cases.json")

    # Preserve EVERY pre-existing dummy-ID assignment and any work done on it.
    if sid in cases:
        return sid

    # Critical: use the same stable ordering in BOTH student and teacher code.
    case_ids = sorted(cases, key=lambda x: (0, int(x)) if x.isdecimal() else (1, x))
    k = len(case_ids)
    if sid.isdecimal():
        index = int(sid) % k
    else:
        index = int.from_bytes(hashlib.sha256(sid.encode("utf-8")).digest(), "big") % k
    return case_ids[index]


def get_problem(student_id, file_path="public_cases.json"):
    sid = str(student_id).strip()
    path = Path(file_path)
    if not path.is_file():
        raise FileNotFoundError("Đặt public_cases.json cùng thư mục notebook.")
    db = json.loads(path.read_text(encoding="utf-8"))
    assigned_id = assign_mssv_to_case(sid, db["cases"])
    case = db["cases"][assigned_id]
    G = nx.Graph()
    for i, xy in enumerate(case["positions"]):
        G.add_node(i, pos=tuple(map(float, xy)))
    for u, v, w in case["edges"]:
        G.add_edge(int(u), int(v), weight=float(w))
    y = np.asarray(case["y"], dtype=float)
    if not nx.is_connected(G) or len(y) != G.number_of_nodes():
        raise ValueError("Dữ liệu đồ thị không hợp lệ")
    return G, y


