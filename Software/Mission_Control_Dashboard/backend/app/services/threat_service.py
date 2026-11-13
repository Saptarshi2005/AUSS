from typing import List, Optional
from datetime import datetime
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from ..models.models import ThreatEvent, AuditLog

class ThreatService:
    @staticmethod
    async def get_threats(db: AsyncSession, status_filter: Optional[str] = None) -> List[ThreatEvent]:
        query = select(ThreatEvent).order_by(ThreatEvent.timestamp.desc())
        if status_filter and status_filter != "ALL":
            query = query.where(ThreatEvent.review_status == status_filter)
        result = await db.execute(query)
        return result.scalars().all()

    @staticmethod
    async def review_threat(db: AsyncSession, contact_id: str, new_status: str, operator_name: str, notes: Optional[str] = None) -> Optional[ThreatEvent]:
        result = await db.execute(select(ThreatEvent).where(ThreatEvent.contact_id == contact_id))
        event = result.scalars().first()
        if event:
            event.review_status = new_status
            event.reviewed_by = operator_name
            event.review_timestamp = datetime.utcnow()
            
            db.add(AuditLog(
                operator_name=operator_name,
                action="REVIEW_THREAT",
                details=f"Contact {contact_id} classified as {new_status}. Notes: {notes or 'N/A'}"
            ))
            await db.commit()
            await db.refresh(event)
        return event

    @staticmethod
    async def seed_initial_threats(db: AsyncSession):
        result = await db.execute(select(ThreatEvent))
        if result.scalars().first():
            return

        # Contact matching screenshot 2
        t1 = ThreatEvent(
            contact_id="DET-NO-005",
            category="diver (unvalidated)",
            confidence_pct=82.0,
            range_m=26.8,
            bearing_deg=-20.2,
            depth_m=13.5,
            sensor_source="FLS",
            model_details="YOLOv8n-underwater · TensorRT FP16 (Jetson Orin Nano)",
            review_status="UNVERIFIED",
            priority="HIGH",
            bounding_box={"x": 35, "y": 28, "width": 30, "height": 38},
            snapshot_url="/images/ref1_system_layout_ui.jpg"
        )
        t2 = ThreatEvent(
            contact_id="DET-NO-004",
            category="submerged object (possible mine)",
            confidence_pct=76.4,
            range_m=41.2,
            bearing_deg=14.5,
            depth_m=14.0,
            sensor_source="FLS",
            model_details="YOLOv8n-underwater · TensorRT FP16",
            review_status="UNVERIFIED",
            priority="HIGH",
            bounding_box={"x": 52, "y": 40, "width": 24, "height": 24},
            snapshot_url="/images/ref1_system_layout_ui.jpg"
        )
        t3 = ThreatEvent(
            contact_id="DET-NO-003",
            category="surface vessel wake signature",
            confidence_pct=89.1,
            range_m=112.0,
            bearing_deg=45.0,
            depth_m=0.0,
            sensor_source="PASSIVE_ACOUSTIC",
            model_details="Acoustic Hydrophone Spectral CNN",
            review_status="CONFIRMED_NEUTRAL",
            reviewed_by="Duty Operator",
            review_timestamp=datetime.utcnow(),
            priority="MEDIUM"
        )
        t4 = ThreatEvent(
            contact_id="DET-NO-002",
            category="marine life (shoal of fish)",
            confidence_pct=94.2,
            range_m=18.5,
            bearing_deg=-65.0,
            depth_m=11.0,
            sensor_source="OPTICAL_HD",
            model_details="YOLOv8n-underwater",
            review_status="FALSE_POSITIVE",
            reviewed_by="Duty Operator",
            review_timestamp=datetime.utcnow(),
            priority="LOW"
        )

        db.add(t1)
        db.add(t2)
        db.add(t3)
        db.add(t4)
        await db.commit()
