import os
import tempfile
import unittest
import zipfile
from pathlib import Path

from career_coach import extract_text_from_resume


class ExtractTextFromResumeTests(unittest.TestCase):
    def test_extracts_text_from_docx_with_quoted_path(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            docx_path = Path(temp_dir) / "resume.docx"
            self._create_docx(docx_path, "Python and AWS")

            quoted_path = f'"{docx_path}"'
            text = extract_text_from_resume(quoted_path)

            self.assertIn("Python and AWS", text)

    def _create_docx(self, path: Path, text: str) -> None:
        content = (
            "<?xml version='1.0' encoding='UTF-8' standalone='yes'?>"
            "<w:document xmlns:w='http://schemas.openxmlformats.org/wordprocessingml/2006/main'>"
            "<w:body><w:p><w:r><w:t>{}</w:t></w:r></w:p></w:body>"
            "</w:document>"
        ).format(text)

        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("[Content_Types].xml", "<?xml version='1.0' encoding='UTF-8' standalone='yes'?><Types xmlns='http://schemas.openxmlformats.org/package/2006/content-types'><Default Extension='rels' ContentType='application/vnd.openxmlformats-package.relationships+xml'/><Default Extension='xml' ContentType='application/xml'/><Override PartName='/word/document.xml' ContentType='application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml'/></Types>")
            archive.writestr("_rels/.rels", "<?xml version='1.0' encoding='UTF-8' standalone='yes'?><Relationships xmlns='http://schemas.openxmlformats.org/package/2006/relationships'><Relationship Id='rId1' Type='http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument' Target='word/document.xml'/></Relationships>")
            archive.writestr("word/document.xml", content)


if __name__ == "__main__":
    unittest.main()
