import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agentaudit.knowledge.parsers import parse_cwe_xml, parse_owasp_html, load_all_knowledge, KnowledgeDoc
from agentaudit.knowledge.chunker import chunk_documents, KnowledgeChunk
from agentaudit.knowledge.retriever import NullRetriever, RetrievedChunk
from agentaudit.knowledge.mapping import CATEGORY_TO_CWE, cwe_ids_for_category, categories_for_cwe

DATA_ROOT = Path(__file__).resolve().parents[1] / "data" / "knowledge"


class CWEParserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cwe_path = DATA_ROOT / "cwe" / "cwec_v4.20.xml"
        if not cwe_path.exists():
            raise unittest.SkipTest("CWE XML not found")
        cls.docs = parse_cwe_xml(cwe_path)

    def test_produces_at_least_900_docs(self):
        self.assertGreaterEqual(len(self.docs), 900)

    def test_cwe_89_present(self):
        doc = next((d for d in self.docs if d.doc_id == "CWE-89"), None)
        self.assertIsNotNone(doc)
        self.assertIn("SQL", doc.title)
        self.assertTrue(doc.text.strip())

    def test_cwe_78_present(self):
        doc = next((d for d in self.docs if d.doc_id == "CWE-78"), None)
        self.assertIsNotNone(doc)
        self.assertIn("Command", doc.title)

    def test_cwe_22_present(self):
        doc = next((d for d in self.docs if d.doc_id == "CWE-22"), None)
        self.assertIsNotNone(doc)

    def test_all_doc_ids_unique(self):
        ids = [d.doc_id for d in self.docs]
        self.assertEqual(len(ids), len(set(ids)))

    def test_source_is_cwe(self):
        for doc in self.docs[:20]:
            self.assertEqual(doc.source, "cwe")

    def test_metadata_has_cwe_id(self):
        for doc in self.docs[:20]:
            self.assertIn("cwe_id", doc.metadata)
            self.assertIsInstance(doc.metadata["cwe_id"], int)


class OWASPParserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        owasp_dir = DATA_ROOT / "owasp"
        if not owasp_dir.exists():
            raise unittest.SkipTest("OWASP data not found")
        cls.docs: list[KnowledgeDoc] = []
        for html_file in owasp_dir.glob("*.html"):
            cls.docs.extend(parse_owasp_html(html_file))

    def test_produces_at_least_10_docs(self):
        self.assertGreaterEqual(len(self.docs), 10)

    def test_source_is_owasp(self):
        for doc in self.docs:
            self.assertEqual(doc.source, "owasp")

    def test_doc_ids_non_empty(self):
        for doc in self.docs:
            self.assertTrue(doc.doc_id.strip())


class ChunkerTests(unittest.TestCase):
    def test_short_doc_not_split(self):
        docs = [KnowledgeDoc("D1", "cwe", "Test", "Short text.", {})]
        chunks = chunk_documents(docs, max_chars=800)
        self.assertEqual(len(chunks), 1)
        self.assertEqual(chunks[0].chunk_id, "D1#0")

    def test_long_doc_split_into_multiple_chunks(self):
        long_text = "This is a sentence. " * 200
        docs = [KnowledgeDoc("D1", "cwe", "Test", long_text, {})]
        chunks = chunk_documents(docs, max_chars=500)
        self.assertGreater(len(chunks), 1)

    def test_metadata_preserved(self):
        docs = [KnowledgeDoc("D1", "cwe", "Test", "Text.", {"cwe_id": 89})]
        chunks = chunk_documents(docs)
        self.assertEqual(chunks[0].metadata["cwe_id"], 89)

    def test_empty_docs_skipped(self):
        docs = [KnowledgeDoc("D1", "cwe", "Test", "  ", {})]
        chunks = chunk_documents(docs)
        self.assertEqual(len(chunks), 0)


class NullRetrieverTests(unittest.TestCase):
    def test_returns_empty_list(self):
        retriever = NullRetriever()
        results = retriever.query("SQL injection")
        self.assertEqual(len(results), 0)


class MappingTests(unittest.TestCase):
    def test_sql_injection_maps_to_cwe_89(self):
        self.assertIn(89, CATEGORY_TO_CWE["SQL Injection"])

    def test_cwe_ids_for_category(self):
        ids = cwe_ids_for_category("SQL Injection")
        self.assertIn(89, ids)

    def test_categories_for_cwe(self):
        cats = categories_for_cwe(89)
        self.assertIn("SQL Injection", cats)

    def test_unknown_category_returns_empty(self):
        ids = cwe_ids_for_category("Nonexistent Category")
        self.assertEqual(ids, [])

    def test_unknown_cwe_returns_empty(self):
        cats = categories_for_cwe(99999)
        self.assertEqual(cats, [])


if __name__ == "__main__":
    unittest.main()
