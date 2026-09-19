from __future__ import annotations

CATEGORY_TO_CWE: dict[str, list[int]] = {
    "SQL Injection": [89, 564],
    "Command Injection": [78, 77, 76],
    "Path Traversal": [22, 23, 36, 37, 40],
    "Secret Exposure": [798, 259, 312, 319],
    "Unsafe Evaluation": [95, 94, 676],
    "Dependency Vulnerability": [1035, 1104],
    "XSS": [79, 80, 83],
    "SSRF": [918, 441],
    "RCE": [94, 77, 78],
    "CSRF": [352],
    "SSTI": [94, 1336],
    "Buffer Overflow": [120, 121, 122, 124, 125, 126, 127, 787, 788, 805],
    "XXE": [611],
    "LDAP Injection": [90],
    "Open Redirect": [601],
    "Insecure Deserialization": [502],
    "Weak Cryptography": [327, 328, 326, 327, 328],
    "Insecure Random": [330, 331, 338],
    "Authentication Bypass": [287, 306, 384],
    "Authorization Bypass": [862, 863, 639],
    "Sensitive Data Exposure": [200, 201, 215, 359],
    "Dangerous Configuration": [16, 215, 489],
    "File Upload": [434, 436],
    "JWT Misconfiguration": [327, 287],
}


def cwe_ids_for_category(category: str) -> list[int]:
    return CATEGORY_TO_CWE.get(category, [])


def categories_for_cwe(cwe_id: int) -> list[str]:
    result: list[str] = []
    for cat, cwe_ids in CATEGORY_TO_CWE.items():
        if cwe_id in cwe_ids:
            result.append(cat)
    return result
