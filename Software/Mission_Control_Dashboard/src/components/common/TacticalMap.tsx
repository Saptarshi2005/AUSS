import React, { useEffect, useRef, useState } from 'react';
import L from 'leaflet';
import { useTelemetry } from '../../context/TelemetryContext';
import { Waypoint } from '../../types/mission';
import { Layers, Maximize2, RotateCcw, Shield } from 'lucide-react';

interface TacticalMapProps {
  height?: string;
  interactive?: boolean;
  onSelectWaypoint?: (wp: Waypoint) => void;
  showAllControls?: boolean;
}

export const TacticalMap: React.FC<TacticalMapProps> = ({
  height = '100%',
  interactive = true,
  onSelectWaypoint,
  showAllControls = true,
}) => {
  const mapContainerRef = useRef<HTMLDivElement>(null);
  const mapInstanceRef = useRef<L.Map | null>(null);
  const vehicleMarkerRef = useRef<L.Marker | null>(null);
  const uncertaintyCircleRef = useRef<L.Circle | null>(null);
  const trailPolylineRef = useRef<L.Polyline | null>(null);
  
  const [tileError, setTileError] = useState(false);
  const [mapLayer, setMapLayer] = useState<'carto_dark' | 'satellite' | 'schematic'>('carto_dark');

  const { navigation, missionPlan, operatingMode } = useTelemetry();

  // Trail history points
  const [trailCoordinates, setTrailCoordinates] = useState<[number, number][]>([
    [12.9850, 80.2500],
    [12.9800, 80.2450],
    [12.9750, 80.2400],
    [12.9716, 80.2371],
  ]);

  // Keep trail updated with vehicle position
  useEffect(() => {
    setTrailCoordinates((prev) => {
      const last = prev[prev.length - 1];
      if (!last || Math.abs(last[0] - navigation.latitude) > 0.0001 || Math.abs(last[1] - navigation.longitude) > 0.0001) {
        return [...prev.slice(-40), [navigation.latitude, navigation.longitude]];
      }
      return prev;
    });
  }, [navigation.latitude, navigation.longitude]);

  // Initialize Map
  useEffect(() => {
    if (!mapContainerRef.current) return;

    if (!mapInstanceRef.current) {
      const map = L.map(mapContainerRef.current, {
        center: [navigation.latitude, navigation.longitude],
        zoom: 13,
        zoomControl: false,
        attributionControl: false,
        scrollWheelZoom: false, // Prevents map from capturing mouse wheel and blocking main page scroll
      });

      // Default Dark Carto tiles for naval look
      const tileUrl = 
        mapLayer === 'satellite'
          ? 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}'
          : 'https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png';

      const tiles = L.tileLayer(tileUrl, {
        maxZoom: 18,
        subdomains: 'abcd',
      });

      tiles.on('tileerror', () => {
        setTileError(true);
      });

      tiles.addTo(map);

      // Add Zoom Control at bottom right
      L.control.zoom({ position: 'bottomright' }).addTo(map);

      // Trajectory Polyline (Cyan tactical line)
      const polyline = L.polyline(trailCoordinates, {
        color: '#00f0ff',
        weight: 3,
        opacity: 0.85,
        dashArray: '4, 4',
      }).addTo(map);
      trailPolylineRef.current = polyline;

      // Geofence Polygon
      if (missionPlan.geofence.length > 0) {
        const geoZone = missionPlan.geofence[0];
        L.polygon(geoZone.coordinates, {
          color: '#ef4444',
          fillColor: '#ef4444',
          fillOpacity: 0.08,
          weight: 1.5,
          dashArray: '6, 6',
        })
          .addTo(map)
          .bindPopup(`<b style="color:#ef4444">${geoZone.name}</b><br/>Depth: ${geoZone.minDepthM}m - ${geoZone.maxDepthM}m`);
      }

      // Waypoints
      missionPlan.waypoints.forEach((wp) => {
        const isReached = wp.status === 'REACHED';
        const isActive = wp.status === 'ACTIVE';

        const wpIcon = L.divIcon({
          className: 'custom-wp-icon',
          html: `<div style="
            width: 22px; 
            height: 22px; 
            border-radius: 50%; 
            background: ${isActive ? '#00f0ff' : isReached ? '#10b981' : '#334155'};
            border: 2px solid ${isActive ? '#ffffff' : '#0f172a'};
            box-shadow: 0 0 10px ${isActive ? '#00f0ff' : 'transparent'};
            display: flex; 
            align-items: center; 
            justify-content: center; 
            color: #040711; 
            font-size: 10px; 
            font-weight: bold; 
            font-family: monospace;
          ">${wp.order}</div>`,
          iconSize: [22, 22],
          iconAnchor: [11, 11],
        });

        const lat = wp.latitude ?? 18.922;
        const lon = wp.longitude ?? 72.8258;
        const marker = L.marker([lat, lon], { icon: wpIcon }).addTo(map);
        marker.bindPopup(`
          <div style="font-family: monospace; font-size: 11px;">
            <b style="color: #00f0ff;">WP ${wp.order}: ${wp.name}</b><br/>
            Target Depth: <b>${wp.targetDepthM} m</b><br/>
            Speed: <b>${wp.targetSpeedMps} m/s</b><br/>
            Action: <b>${wp.action}</b><br/>
            Status: <b>${wp.status}</b>
          </div>
        `);

        if (onSelectWaypoint) {
          marker.on('click', () => onSelectWaypoint(wp));
        }
      });

      // Seabed Dock Marker
      const dockIcon = L.divIcon({
        className: 'custom-dock-icon',
        html: `<div style="
          width: 26px; 
          height: 26px; 
          border-radius: 4px; 
          background: #1e1b4b; 
          border: 2px solid #a855f7; 
          display: flex; 
          align-items: center; 
          justify-content: center; 
          color: #c084fc; 
          font-size: 9px; 
          font-weight: bold; 
          font-family: monospace;
          box-shadow: 0 0 10px rgba(168, 85, 247, 0.4);
        ">WPT</div>`,
        iconSize: [26, 26],
        iconAnchor: [13, 13],
      });
      L.marker([12.9820, 80.2460], { icon: dockIcon })
        .addTo(map)
        .bindPopup('<b style="color:#c084fc">Seabed Dock Gate Alpha #101</b><br/>Depth: 15m<br/>LCC-LCC Resonant WPT Inductive Pad');

      // Vehicle Marker (Tactical submarine SVG with heading rotation)
      const subHtml = `
        <div style="
          transform: rotate(${navigation.headingDeg}deg); 
          transition: transform 0.5s ease;
          width: 36px;
          height: 36px;
          display: flex;
          align-items: center;
          justify-content: center;
        ">
          <svg width="34" height="34" viewBox="0 0 34 34" fill="none" xmlns="http://www.w3.org/2000/svg">
            <circle cx="17" cy="17" r="16" fill="#00f0ff" fill-opacity="0.2" stroke="#00f0ff" stroke-width="1.5" stroke-dasharray="3 2"/>
            <path d="M17 3L23 26L17 21L11 26L17 3Z" fill="#00f0ff" stroke="#ffffff" stroke-width="1.2"/>
            <circle cx="17" cy="17" r="3" fill="#ffffff"/>
          </svg>
        </div>
      `;

      const subIcon = L.divIcon({
        className: 'custom-sub-icon',
        html: subHtml,
        iconSize: [36, 36],
        iconAnchor: [18, 18],
      });

      const vehicleMarker = L.marker([navigation.latitude, navigation.longitude], { icon: subIcon, zIndexOffset: 1000 }).addTo(map);
      vehicleMarkerRef.current = vehicleMarker;

      // Position Covariance Uncertainty Circle (shows EKF growth underwater per §5.3)
      const circle = L.circle([navigation.latitude, navigation.longitude], {
        radius: navigation.positionUncertaintyRadiusM * 5, // Visual magnification
        color: '#f59e0b',
        fillColor: '#f59e0b',
        fillOpacity: 0.12,
        weight: 1,
        dashArray: '3, 3',
      }).addTo(map);
      uncertaintyCircleRef.current = circle;

      mapInstanceRef.current = map;
    } else {
      // Update existing markers
      const map = mapInstanceRef.current;
      if (vehicleMarkerRef.current) {
        vehicleMarkerRef.current.setLatLng([navigation.latitude, navigation.longitude]);
        const subHtml = `
          <div style="
            transform: rotate(${navigation.headingDeg}deg); 
            transition: transform 0.5s ease;
            width: 36px;
            height: 36px;
            display: flex;
            align-items: center;
            justify-content: center;
          ">
            <svg width="34" height="34" viewBox="0 0 34 34" fill="none" xmlns="http://www.w3.org/2000/svg">
              <circle cx="17" cy="17" r="16" fill="#00f0ff" fill-opacity="0.2" stroke="#00f0ff" stroke-width="1.5" stroke-dasharray="3 2"/>
              <path d="M17 3L23 26L17 21L11 26L17 3Z" fill="#00f0ff" stroke="#ffffff" stroke-width="1.2"/>
              <circle cx="17" cy="17" r="3" fill="#ffffff"/>
            </svg>
          </div>
        `;
        vehicleMarkerRef.current.setIcon(
          L.divIcon({
            className: 'custom-sub-icon',
            html: subHtml,
            iconSize: [36, 36],
            iconAnchor: [18, 18],
          })
        );
      }

      if (uncertaintyCircleRef.current) {
        uncertaintyCircleRef.current.setLatLng([navigation.latitude, navigation.longitude]);
        uncertaintyCircleRef.current.setRadius(navigation.positionUncertaintyRadiusM * 5);
      }

      if (trailPolylineRef.current) {
        trailPolylineRef.current.setLatLngs(trailCoordinates);
      }
    }
  }, [navigation.latitude, navigation.longitude, navigation.headingDeg, navigation.positionUncertaintyRadiusM, mapLayer, trailCoordinates, missionPlan, onSelectWaypoint]);

  const recenterVehicle = () => {
    if (mapInstanceRef.current) {
      mapInstanceRef.current.setView([navigation.latitude, navigation.longitude], 14, { animate: true });
    }
  };

  return (
    <div className="relative w-full overflow-hidden rounded-lg border border-naval-700/80 bg-naval-950" style={{ height }}>
      {/* Map Container */}
      <div ref={mapContainerRef} className="w-full h-full" />

      {/* Fallback Schematic Notice if tiles blocked */}
      {tileError && (
        <div className="absolute top-3 left-3 z-[1000] bg-naval-900/90 border border-amber-500/50 rounded px-2.5 py-1 text-[11px] font-mono text-amber-300 shadow-md">
          Tactical Offline Mode: Leaflet active with local overlay coordinates
        </div>
      )}

      {/* Top Left: Navigation Metadata HUD */}
      <div className="absolute top-3 left-3 z-[1000] bg-naval-900/90 backdrop-blur border border-naval-700/80 rounded px-3 py-2 text-xs font-mono shadow-tactical-cyan space-y-1">
        <div className="flex items-center space-x-2 text-cyan-tactical font-bold text-[11px]">
          <span className="w-2 h-2 rounded-full bg-cyan-400 animate-pulse" />
          <span>AUSS-AUV-01 | TRACKING</span>
        </div>
        <div className="text-[11px] text-slate-300">
          LAT: <span className="text-white font-semibold">{navigation.latitude.toFixed(5)}° N</span>
        </div>
        <div className="text-[11px] text-slate-300">
          LON: <span className="text-white font-semibold">{navigation.longitude.toFixed(5)}° E</span>
        </div>
        <div className="text-[10px] text-slate-400">
          SRC: <span className="text-emerald-400 font-semibold">{navigation.positionSource}</span>
        </div>
        <div className="text-[10px] text-slate-400">
          UNCERTAINTY: <span className="text-amber-300">±{navigation.positionUncertaintyRadiusM.toFixed(1)} m</span>
        </div>
      </div>

      {/* Controls Overlay */}
      {showAllControls && (
        <div className="absolute top-3 right-3 z-[1000] flex flex-col space-y-1.5 bg-naval-900/90 backdrop-blur border border-naval-700/80 rounded p-1.5 shadow-md">
          <button
            onClick={recenterVehicle}
            className="p-1.5 rounded bg-naval-800 hover:bg-naval-750 text-cyan-tactical border border-cyan-500/30 transition-colors"
            title="Recenter on Submarine"
          >
            <RotateCcw className="w-4 h-4" />
          </button>
          <button
            onClick={() => setMapLayer(mapLayer === 'carto_dark' ? 'satellite' : 'carto_dark')}
            className={`p-1.5 rounded border transition-colors ${
              mapLayer === 'satellite'
                ? 'bg-cyan-500/20 border-cyan-400 text-cyan-300'
                : 'bg-naval-800 hover:bg-naval-750 text-slate-300 border-naval-700'
            }`}
            title="Toggle Satellite / Tactical Dark Tile Layer"
          >
            <Layers className="w-4 h-4" />
          </button>
        </div>
      )}

      {/* Bottom Map Legend */}
      <div className="absolute bottom-3 left-3 z-[1000] bg-naval-950/85 backdrop-blur border border-naval-750 rounded px-2.5 py-1 text-[10px] font-mono text-slate-400 flex items-center space-x-3">
        <span className="flex items-center space-x-1">
          <span className="w-2.5 h-0.5 bg-cyan-400 inline-block" />
          <span>Track History</span>
        </span>
        <span className="flex items-center space-x-1">
          <span className="w-2 h-2 rounded-full border border-amber-400 bg-amber-400/20 inline-block" />
          <span>EKF Covariance</span>
        </span>
        <span className="flex items-center space-x-1">
          <span className="w-2.5 h-0.5 bg-red-500 inline-block" />
          <span>Geofence Limit</span>
        </span>
      </div>
    </div>
  );
};
