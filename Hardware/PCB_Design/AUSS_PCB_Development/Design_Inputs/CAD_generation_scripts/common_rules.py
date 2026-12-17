# Net classes and DRC rules shared by the AUSS boards (starting values; fabricator capability to confirm, D-20)
CLASSES = [
    dict(name='Default', clr=0.15, w=0.25, via=0.6, drill=0.3),
    dict(name='PWR_HIGH', clr=0.2, w=2.5, via=0.8, drill=0.4),
    dict(name='PWR_MED', clr=0.2, w=1.0, via=0.8, drill=0.4),
    dict(name='PWR_LOW', clr=0.2, w=0.5, via=0.6, drill=0.3),
    dict(name='SENSE', clr=0.2, w=0.3, via=0.6, drill=0.3),
]
RULES = {"min_clearance": 0.15, "min_track_width": 0.2, "min_via_diameter": 0.6, "min_via_annular_width": 0.13,
         "min_through_hole_diameter": 0.2, "min_hole_to_hole": 0.25, "min_hole_clearance": 0.25, "min_copper_edge_clearance": 0.5,
         "min_silk_clearance": 0.0, "min_text_height": 0.8, "min_text_thickness": 0.12, "min_microvia_diameter": 0.2, "min_microvia_drill": 0.1,
         "allow_blind_buried_vias": False, "allow_microvias": False, "max_error": 0.005, "solder_mask_to_copper_clearance": 0.0,
         "use_height_for_length_calcs": True, "min_resolved_spokes": 1}
