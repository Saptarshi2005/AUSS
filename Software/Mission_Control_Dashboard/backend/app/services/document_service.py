import os
import shutil
import hashlib
from typing import List, Optional
from datetime import datetime
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from ..models.models import Document

STORAGE_DOCS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../storage/documents"))
REFERENCE_DOCS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../reference_docs"))

os.makedirs(STORAGE_DOCS_DIR, exist_ok=True)

class DocumentService:
    @staticmethod
    def calculate_sha256(filepath: str) -> str:
        hasher = hashlib.sha256()
        with open(filepath, "rb") as f:
            while chunk := f.read(65536):
                hasher.update(chunk)
        return hasher.hexdigest()

    @staticmethod
    async def get_all_documents(db: AsyncSession, category: Optional[str] = None, search: Optional[str] = None) -> List[Document]:
        query = select(Document).order_by(Document.upload_date.desc())
        if category and category != "ALL":
            query = query.where(Document.category == category)
        
        result = await db.execute(query)
        docs = result.scalars().all()

        if search:
            search_lower = search.lower()
            docs = [d for d in docs if search_lower in d.title.lower() or search_lower in d.filename.lower() or search_lower in d.category.lower()]

        return docs

    @staticmethod
    async def get_document_by_id(db: AsyncSession, doc_id: int) -> Optional[Document]:
        result = await db.execute(select(Document).where(Document.id == doc_id))
        return result.scalars().first()

    @staticmethod
    async def save_uploaded_file(db: AsyncSession, file_content: bytes, original_name: str, title: str, category: str, version: str = "1.0") -> Document:
        timestamp_prefix = datetime.utcnow().strftime("%Y%m%d_%H%M%S_")
        safe_filename = timestamp_prefix + original_name.replace(" ", "_")
        dest_path = os.path.join(STORAGE_DOCS_DIR, safe_filename)

        with open(dest_path, "wb") as f:
            f.write(file_content)

        file_size = len(file_content)
        checksum = hashlib.sha256(file_content).hexdigest()

        # Deduce mime type
        ext = os.path.splitext(original_name)[1].lower()
        mime_map = {
            ".pdf": "application/pdf",
            ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            ".pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation",
            ".png": "image/png",
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".csv": "text/csv",
            ".txt": "text/plain",
        }
        mime_type = mime_map.get(ext, "application/octet-stream")

        doc = Document(
            title=title or original_name,
            filename=safe_filename,
            original_name=original_name,
            file_path=dest_path,
            category=category,
            file_size_bytes=file_size,
            mime_type=mime_type,
            upload_date=datetime.utcnow(),
            version=version,
            checksum_sha256=checksum
        )

        db.add(doc)
        await db.commit()
        await db.refresh(doc)
        return doc

    @staticmethod
    async def delete_document(db: AsyncSession, doc_id: int) -> bool:
        doc = await DocumentService.get_document_by_id(db, doc_id)
        if not doc:
            return False

        if os.path.exists(doc.file_path):
            try:
                os.remove(doc.file_path)
            except Exception:
                pass

        await db.delete(doc)
        await db.commit()
        return True

    @staticmethod
    async def seed_initial_documents(db: AsyncSession):
        # Check if documents already exist in DB
        result = await db.execute(select(Document))
        existing = result.scalars().first()
        if existing:
            return

        # Pre-seed verified reference documents from reference_docs
        known_docs = [
            ("Master Engineering Reference Handbook (9 Chapters)", "UPDATED_MASTER_ENGINEERING_REFERENCE_HANDBOOK.docx", "Master Engineering Handbook", "reference_docs/handbook/UPDATED_MASTER_ENGINEERING_REFERENCE_HANDBOOK.docx"),
            ("AUSS Hardware Bill of Materials & Procurement Matrix", "AUSS_Hardware_BOM.xlsx", "Component Specifications", "reference_docs/AUSS_Hardware_BOM.xlsx"),
            ("AUSS System Architecture & Concept Diagrams", "Auss engineering concept diagrams .docx", "System Architecture", "reference_docs/Auss engineering concept diagrams .docx"),
            ("Naval Electronics Schematic & 24V Wiring", "ref2_schematic_wiring_24v.jpg", "Circuit Diagrams", "reference_docs/images/ref2_schematic_wiring_24v.jpg"),
            ("Electronics System Design & 48V Power Distribution", "ref3_electronics_design_48v.jpg", "Circuit Diagrams", "reference_docs/images/ref3_electronics_design_48v.jpg"),
            ("4-Compartment Exploded Submarine Architecture", "ref1_system_layout_ui.jpg", "Mechanical Design", "reference_docs/images/ref1_system_layout_ui.jpg"),
            ("Satellite Communication Surfacing Mast Topology", "Integrating satellite communication.docx", "System Architecture", "reference_docs/Integrating satellite communication.docx"),
            ("AUSS Autonomous Underwater Drone Patent Specification", "AUSD_Patent.doc", "Research Papers", "reference_docs/AUSD_Patent.doc"),
            ("AUSS IEEE Transactions Peer-Reviewed Manuscript", "AUSS_IEEE_Transactions_Manuscript.docx", "Research Papers", "reference_docs/paper/AUSS_IEEE_Transactions_Manuscript.docx"),
            ("Phase 1 Final Engineering Progress Report", "AUSS_Phase1_Progress_Report_Final.pdf", "Technical Reports", "reference_docs/offical document for  clg /AUSS_Phase1_Progress_Report_Final.pdf"),
            ("AUSS Firmware Implementation & Multi-Task Loop", "meaga_code_for_AUSD.ino", "Other Documents", "reference_docs/meaga_code_for_AUSD/meaga_code_for_AUSD.ino"),
        ]

        workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../"))

        for title, orig_name, category, rel_path in known_docs:
            src_path = os.path.join(workspace_root, rel_path)
            if os.path.exists(src_path):
                dest_filename = f"preloaded_{orig_name.replace(' ', '_')}"
                dest_path = os.path.join(STORAGE_DOCS_DIR, dest_filename)
                shutil.copy2(src_path, dest_path)
                file_size = os.path.getsize(dest_path)
                checksum = DocumentService.calculate_sha256(dest_path)

                doc = Document(
                    title=title,
                    filename=dest_filename,
                    original_name=orig_name,
                    file_path=dest_path,
                    category=category,
                    file_size_bytes=file_size,
                    mime_type="application/octet-stream",
                    upload_date=datetime.utcnow(),
                    version="1.0-OFFICIAL",
                    checksum_sha256=checksum
                )
                db.add(doc)

        await db.commit()
