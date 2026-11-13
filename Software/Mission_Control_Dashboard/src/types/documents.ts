// Engineering Document Library Types for AUSS
// Follows the 17 exact categories requested by naval mission specifications

export type DocumentCategory = 
  | '1. Master Engineering Handbook'
  | '2. System Architecture'
  | '3. Electronics and Power Architecture'
  | '4. Schematic Circuit Diagrams'
  | '5. Wiring and Pinout References'
  | '6. Bill of Materials'
  | '7. Pressure Hull and Mechanical Design'
  | '8. Sensor Datasheets'
  | '9. Embedded Software and Firmware'
  | '10. ROS 2 and micro-ROS'
  | '11. Navigation and Sensor Fusion'
  | '12. Sonar, SLAM, and AI'
  | '13. Communication and SATCOM'
  | '14. Testing and Validation'
  | '15. Safety and Failsafe Procedures'
  | '16. Mission Reports and Maintenance Logs'
  | '17. Research Papers and References';

export interface EngineeringDocument {
  id: string;
  title: string;
  category: DocumentCategory;
  fileFormat: 'DOCX' | 'PDF' | 'XLSX' | 'PPTX' | 'PNG' | 'SVG' | 'C_CPP';
  fileName: string;
  fileSizeStr: string;
  fileSizeKb?: number;
  lastUpdated: string;
  version: string;
  author: string;
  status: 'VERIFIED_AVAILABLE' | 'DOCUMENT_REQUIRED' | 'DRAFT_IN_REVIEW';
  summary: string;
  sourcePath?: string;
  sha256Hash?: string;
  tags: string[];
  extractedKeywords?: string[];
  sectionsCount?: number;
}
