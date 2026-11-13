from typing import List, Optional, Dict, Any
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from ..models.models import Mission, Waypoint
from ..schemas.schemas import MissionCreate, WaypointSchema

class MissionService:
    @staticmethod
    async def get_all_missions(db: AsyncSession) -> List[Mission]:
        result = await db.execute(
            select(Mission).options(selectinload(Mission.waypoints)).order_by(Mission.created_at.desc())
        )
        return result.scalars().all()

    @staticmethod
    async def get_mission_by_id(db: AsyncSession, mission_id_str: str) -> Optional[Mission]:
        result = await db.execute(
            select(Mission).where(Mission.mission_id == mission_id_str).options(selectinload(Mission.waypoints))
        )
        return result.scalars().first()

    @staticmethod
    async def create_mission(db: AsyncSession, mission_data: MissionCreate) -> Mission:
        mission = Mission(
            mission_id=mission_data.mission_id,
            name=mission_data.name,
            description=mission_data.description,
            target_depth_m=mission_data.target_depth_m,
            total_duration_s=mission_data.total_duration_s,
            status="DRAFT"
        )
        db.add(mission)
        await db.flush()

        for wp in mission_data.waypoints:
            waypoint = Waypoint(
                mission_id=mission.id,
                order=wp.order,
                name=wp.name,
                latitude=wp.latitude,
                longitude=wp.longitude,
                x_m=wp.x_m,
                y_m=wp.y_m,
                target_depth_m=wp.target_depth_m,
                target_speed_mps=wp.target_speed_mps,
                loiter_s=wp.loiter_s,
                action=wp.action,
                status=wp.status
            )
            db.add(waypoint)

        await db.commit()
        await db.refresh(mission)
        return mission

    @staticmethod
    async def update_mission_status(db: AsyncSession, mission_id_str: str, status: str) -> Optional[Mission]:
        mission = await MissionService.get_mission_by_id(db, mission_id_str)
        if mission:
            mission.status = status
            await db.commit()
            await db.refresh(mission)
        return mission

    @staticmethod
    async def delete_mission(db: AsyncSession, mission_id_str: str) -> bool:
        mission = await MissionService.get_mission_by_id(db, mission_id_str)
        if not mission:
            return False
        await db.delete(mission)
        await db.commit()
        return True

    @staticmethod
    async def seed_initial_missions(db: AsyncSession):
        result = await db.execute(select(Mission))
        if result.scalars().first():
            return

        # 1. Harbour survey patrol (AUSS-SIM-001) from handbook and screenshot
        m1 = Mission(
            mission_id="AUSS-SIM-001",
            name="Harbour survey patrol — nominal",
            description="Lawnmower FLS survey of the simulated basin at 12–14 m, return to recovery point, surface GNSS fix and drift discharge (§5.3).",
            status="IN_PROGRESS",
            target_depth_m=14.0,
            total_duration_s=6720
        )
        db.add(m1)
        await db.flush()

        # 16 Waypoints for Lawnmower survey
        wps_m1 = [
            (1, "Launch & Descent Gateway", 12.9850, 80.2500, 50.0, 50.0, 5.0, 1.2, 0, "DESCEND", "REACHED"),
            (2, "Depth Hold Calibration", 12.9830, 80.2480, 150.0, 60.0, 14.0, 1.5, 30, "CALIBRATE", "REACHED"),
            (3, "Survey Ingress Point Alpha", 12.9810, 80.2460, 250.0, 60.0, 14.0, 1.5, 0, "SURVEY", "REACHED"),
            (4, "Lawnmower Leg 1 East", 12.9790, 80.2440, 550.0, 60.0, 14.0, 1.5, 0, "SURVEY", "REACHED"),
            (5, "Turn 1 North Stepping", 12.9780, 80.2430, 580.0, 105.0, 14.0, 1.0, 15, "TURN", "REACHED"),
            (6, "Lawnmower Leg 2 West", 12.9760, 80.2410, 100.0, 105.0, 14.0, 1.5, 0, "SURVEY", "REACHED"),
            (7, "Turn 2 North Stepping", 12.9750, 80.2400, 80.0, 150.0, 14.0, 1.0, 15, "TURN", "REACHED"),
            (8, "Lawnmower Leg 3 East", 12.9740, 80.2390, 550.0, 150.0, 14.0, 1.5, 0, "SURVEY", "REACHED"),
            (9, "Turn 3 North Stepping", 12.9730, 80.2380, 580.0, 195.0, 14.0, 1.0, 15, "TURN", "REACHED"),
            (10, "Lawnmower Leg 4 West", 12.9720, 80.2375, 100.0, 195.0, 14.0, 1.5, 0, "SURVEY", "REACHED"),
            (11, "Turn 4 North Stepping", 12.9718, 80.2372, 80.0, 240.0, 14.0, 1.0, 15, "TURN", "REACHED"),
            (12, "Lawnmower Leg 5 East (Active)", 12.9716, 80.2371, 542.1, 223.5, 14.0, 1.5, 0, "SURVEY", "ACTIVE"),
            (13, "Turn 5 North Stepping", 12.9700, 80.2360, 580.0, 285.0, 14.0, 1.0, 15, "TURN", "PENDING"),
            (14, "Lawnmower Leg 6 West", 12.9690, 80.2350, 100.0, 285.0, 14.0, 1.5, 0, "SURVEY", "PENDING"),
            (15, "Ascent Gateway Bravo", 12.9680, 80.2340, 80.0, 320.0, 4.0, 1.0, 60, "ASCEND", "PENDING"),
            (16, "Recovery & Surface Dock Point", 12.9670, 80.2330, 50.0, 350.0, 0.0, 0.5, 120, "DOCK", "PENDING"),
        ]

        for order, name, lat, lon, xm, ym, depth, spd, loiter, act, st in wps_m1:
            db.add(Waypoint(
                mission_id=m1.id,
                order=order,
                name=name,
                latitude=lat,
                longitude=lon,
                x_m=xm,
                y_m=ym,
                target_depth_m=depth,
                target_speed_mps=spd,
                loiter_s=loiter,
                action=act,
                status=st
            ))

        # 2. Pipeline Integrity Survey (AUSS-SIM-002)
        m2 = Mission(
            mission_id="AUSS-SIM-002",
            name="Deep Trench Bathymetry & DVL Bottom Lock",
            description="Continuous seabed cross-section profiling down to 42m with DVL-A50 acoustic lock verification.",
            status="APPROVED",
            target_depth_m=42.0,
            total_duration_s=5400
        )
        db.add(m2)
        await db.commit()
