from typing import List, Optional
from datetime import datetime
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from ..models.models import Alert, AuditLog

class AlertService:
    @staticmethod
    async def get_alerts(db: AsyncSession, severity: Optional[str] = None, unacknowledged_only: bool = False) -> List[Alert]:
        query = select(Alert).order_by(Alert.timestamp.desc())
        if severity and severity != "ALL":
            query = query.where(Alert.severity == severity)
        if unacknowledged_only:
            query = query.where(Alert.acknowledged == False)
        
        result = await db.execute(query)
        return result.scalars().all()

    @staticmethod
    async def acknowledge_alert(db: AsyncSession, alert_id: int, operator_name: str, notes: Optional[str] = None) -> Optional[Alert]:
        result = await db.execute(select(Alert).where(Alert.id == alert_id))
        alert = result.scalars().first()
        if alert:
            alert.acknowledged = True
            alert.acknowledged_by = operator_name
            alert.acknowledged_at = datetime.utcnow()
            if notes:
                alert.notes = notes
            
            # Log audit
            db.add(AuditLog(
                operator_name=operator_name,
                action="ACKNOWLEDGE_ALERT",
                details=f"Alert #{alert.id} ({alert.severity}: {alert.description}) acknowledged."
            ))
            await db.commit()
            await db.refresh(alert)
        return alert

    @staticmethod
    async def seed_initial_alerts(db: AsyncSession):
        result = await db.execute(select(Alert))
        if result.scalars().first():
            return

        # 1 active unack alert matching screenshot
        a1 = Alert(
            severity="WARNING",
            category="DETECTION",
            description="ALERT Contact DET-NO-005 requires operator review (FLS conf 0.82)",
            source="YOLOv8_SURVEILLANCE",
            acknowledged=False
        )
        a2 = Alert(
            severity="INFORMATION",
            category="COMMS",
            description="ACOUSTIC THREAT_FRAME RECEIVED from AUSS-01 (64 bps link)",
            source="WATER_LINKED_M64",
            acknowledged=True,
            acknowledged_by="Duty Operator",
            acknowledged_at=datetime.utcnow()
        )
        db.add(a1)
        db.add(a2)
        await db.commit()
