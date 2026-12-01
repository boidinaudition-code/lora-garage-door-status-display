#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-SA-4.0
"""V15: cross-check firmware, CAD, BOM, photo facade details and current README.

This test checks repository claims and source constants, NOT actual hardware fit.
"""
import json
import re
from pathlib import Path
root=Path(__file__).resolve().parent.parent
s=(root/"cad/generate_cad.py").read_text(encoding="utf-8")
read=(root/"README.md").read_text(encoding="utf-8")
cadread=(root/"cad/README.md").read_text(encoding="utf-8")
platform=(root/"platformio.ini").read_text(encoding="utf-8")
firm=(root/"src/main.cpp").read_text(encoding="utf-8")
b=json.loads((root/"cad/bom_dimensions_v1.json").read_text(encoding="utf-8"))
m=json.loads((root/"cad/vendor_models/manifest.json").read_text(encoding="utf-8"))
hardware=json.loads((root/"cad/hardware_bom_v5.json").read_text(encoding="utf-8"))
assert b["cad"]["shell_width_mm"] == m["design"]["shell_mm"][0] == 105.6
assert b["cad"]["printed_door_exact_width_mm"] == m["design"]["door_panel_mm"][0] == 55.0
assert b["cad"]["servo_cable_clip_count"] == m["design"]["servo_cable_clips_count"] == 4
assert b["cad"]["cable_eyes_qty"] == m["design"]["cable_eye_qty"] == 0
assert b["cad"]["compact_left_bearing_width_mm"] == m["design"]["compact_left_bearing_width_mm"] == 4.6
assert b["cad"]["roof_bac_acier_rib_count"] == m["design"]["roof_bac_acier_rib_count"] == 9
assert b["cad"]["roof_front_fascia_bac_acier_rib_count"] == m["design"]["roof_front_fascia_standing_seams_count"] == 9
assert b["cad"]["mailbox_opening_to_black_left_gap_mm"] == m["design"]["mailbox_visible_gap_to_opening_mm"] == 5.0
assert b["cad"]["shell_depth_mm"] == m["design"]["shell_mm"][1] == 85
assert b["cad"]["attic_ceiling_depth_mm"] == m["design"]["attic_false_ceiling_mm"][1] == 25
assert b["cad"]["service_tray_mm"] == [100.2,25]
assert b["cad"]["garage_depth_reduction_from_v11_mm"] == 15.0
assert b["cad"]["usb_c_board_nominal_xyz_min_mm"] == m["design"]["usb_c_reference_board_nominal_xyz_min_mm"] == [45.3,59.4,9.3]
assert b["cad"]["usb_c_carrier_nominal_xyz_min_mm"] == m["design"]["usb_c_carrier_min_xyz_mm"] == [41.7,57.4,3]
assert b["cad"]["usb_c_strap_tunnel_ys_mm"] == m["design"]["usb_c_carrier_strap_tunnel_ys_mm"] == [64,74.5]
assert b["cad"]["internal_cable_riser_x0_y0_z0_mm"] == m["design"]["cable_riser_wall_position_xyz_mm"] == [90,78.6,14]
assert [b["cad"]["front_height_mm"],b["cad"]["back_height_mm"]] == m["design"]["roof_z_front_back_mm"] == [62,78]
assert b["cad"]["door_opening_mm"] == [55.6,42]
assert b["cad"]["door_panel_mm"] == [55,41.4,2.4]
assert b["cad"]["fit_per_face_mm"] == 0.3
assert b["cad"]["wall_mm"] >= 2.0
assert b["cad"]["orange_led_center_x_mm"] == m["design"]["led_orange_center_xz_mm"][0] == 5.3
assert b["cad"]["attic_internal_light_holder_xy_mm"] == m["design"]["attic_led_holder_xy_mm"] == [52.8,65]
assert b["cad"]["led_holder_pin_diameter_mm"] == 2
assert b["cad"]["led_holder_hole_diameter_mm"] == 2.6
assert b["cad"]["servo_base_mount_count"] == m["design"]["servo_mounting_pilot_count"] == 4
assert b["cad"]["servo_lug_pitch_mm"] == m["design"]["servo_ear_screws_pitch_z_mm"] == 29
assert b["cad"]["servo_lug_notch_nominal_d_mm"] == m["design"]["servo_ear_open_notches_d_mm"] == 2
assert b["cad"]["servo_lug_screw_count"] == m["design"]["servo_ear_mount_count"] == 2
assert b["cad"]["servo_lug_underside_from_base_confirmed_mm"] == m["design"]["servo_lug_underside_from_base_manufacturer_mm"] == 16.0
assert b["cad"]["servo_lug_support_face_from_shaft_tip_nominal_mm"] == m["design"]["servo_lug_printed_boss_face_x_from_shaft_tip_mm"] == 14.3
assert b["cad"]["servo_lug_mount_axial_clearance_mm"] == m["design"]["servo_lug_printed_boss_axial_fit_mm"] == 0.3
assert m["design"]["servo_mount_visual_estimates_drive_geometry"] is False
assert b["cad"]["servo_lug_boss_d_mm"] == 5.8
assert b["cad"]["servo_dms_mg90_drawing_exact_ear_case_y_width_mm"] == m["design"]["servo_dms_mg90_drawing_exact_ear_case_width_mm"] == [33,23,12]
assert b["cad"]["servo_dms_mg90_drawing_output_axis_case_end_offset_mm"] == m["design"]["servo_dms_mg90_shaft_from_case_end_mm"] == 6
assert b["cad"]["servo_dms_mg90_drawing_output_axis_near_ear_end_offset_mm"] == m["design"]["servo_dms_mg90_shaft_from_near_ear_end_mm"] == 11
assert b["cad"]["servo_lug_centres_z_from_drawing_mm"] == m["design"]["servo_ear_centres_z_from_drawing_mm"] == [25.4,54.4]
assert b["cad"]["servo_pilot_entrance_d_depth_mm"] == m["design"]["servo_ear_pilot_leadin_d_depth_mm"] == [2.3,0.45]
assert b["cad"]["servo_spine_gussets_count"] == m["design"]["servo_rear_spine_gussets_count"] == 2
assert b["cad"]["servo_cable_exit_notch_upper_width_x_mm"] == m["design"]["servo_cable_exit_notch_x_width_mm"] == 5
assert b["cad"]["optional_print_calibration_coupons_count"] == m["design"]["calibration_coupons_count"] == 4
assert "D_DMS_MG90_oreilles_entraxe29" in (root/"cad/generate_fit_coupons.py").read_text()
assert b["cad"]["usb_c_breakout_vendor_code"] == m["design"]["usb_c_breakout_code"] == "Gotronic 49067"
# V9 photo-derived roof/letterbox geometry: no electrical or hardware change.
assert b["cad"]["roof_bac_acier_rib_count"] == m["design"]["roof_bac_acier_rib_count"] == 9
assert b["cad"]["roof_bac_acier_rib_pitch_mm"] == m["design"]["roof_bac_acier_rib_pitch_mm"] == 11.5
assert b["cad"]["roof_bac_acier_rib_rise_above_original_surface_mm"] == m["design"]["roof_bac_acier_rib_rise_mm"] == 0.95
assert b["cad"]["mailbox_pocket_width_height_depth_mm"] == m["design"]["mailbox_pocket_width_height_depth_mm"] == [7.6,7.6,1.05]
assert b["cad"]["mailbox_insert_width_height_thickness_mm"] == m["design"]["mailbox_insert_width_height_thickness_mm"] == [7,7,0.75]
assert b["cad"]["mailbox_insert_linear_reduction_from_v9_percent"] == m["design"]["mailbox_insert_reduction_linear_percent_vs_v9"] == 30
assert b["cad"]["roof_front_fascia_bac_acier_rib_count"] == m["design"]["roof_front_fascia_standing_seams_count"] == 9
assert b["cad"]["orange_led_center_z_mm"] == m["design"]["led_orange_center_xz_mm"][1] == 32.0
assert b["cad"]["orange_led_body_flange_d_mm"] == m["design"]["orange_led_drawing_body_flange_d_mm"] == [5,5.9]
assert b["cad"]["orange_led_body_total_length_mm"] == m["design"]["orange_led_drawing_front_to_flange_back_mm"] == 8.6
assert b["cad"]["orange_led_body_flange_socket_d_mm"] == m["design"]["orange_led_body_flange_bores_mm"] == [5.6,6.5]
assert b["cad"]["orange_led_lead_pitch_mm"] == m["design"]["orange_led_drawing_pins_pitch_mm"] == 2.54
assert b["cad"]["orange_led_mount_location"].startswith("front left white pier")
assert m["design"]["orange_led_at_bearing_left"] is True
assert b["cad"]["mailbox_separate_black_part"] is True
assert m["design"]["mailbox_insert_separate_stl"] is True
assert b["cad"]["mailbox_print_part"] == "10_boite_aux_lettres_noire"
assert b["cad"]["cad_printable_part_count"] == m["design"]["cad_printable_count"] == 13
assert b["cad"]["cad_step_export_count"] == m["design"]["cad_step_count"] == 16
# Exact same signed-off visual-driven facade details in BOM, CAD manifest
# and canonical README; facade is static and must not claim intercom works.
assert b["cad"]["pedestrian_door_pocket_origin_xz_mm"] == m["design"]["pedestrian_door_pocket_xz_mm"] == [83.3,3.25]
assert b["cad"]["pedestrian_door_pocket_wh_depth_mm"] == m["design"]["pedestrian_door_pocket_wh_depth_mm"] == [17.6,38.4,1.0]
assert b["cad"]["pedestrian_door_black_panel_wh_t_mm"] == m["design"]["pedestrian_door_panel_wh_thickness_mm"] == [17.,37.8,0.76]
assert b["cad"]["pedestrian_mailbox_black_face_gap_mm"] == m["design"]["pedestrian_mailbox_gap_mm"] == 5.0
assert b["cad"]["pedestrian_black_left_x_mm"] == m["design"]["pedestrian_black_left_x_mm"] == 83.6
assert b["cad"]["pedestrian_black_right_x_mm"] == m["design"]["pedestrian_black_right_x_mm"] == 100.6
assert b["cad"]["mailbox_visible_black_left_x_mm"] == m["design"]["mailbox_black_left_x_mm"] == 71.6
assert b["cad"]["mailbox_black_right_x_mm"] == m["design"]["mailbox_black_right_x_mm"] == 78.6
assert b["cad"]["mailbox_pocket_xz_mm"] == m["design"]["mailbox_pocket_xz_mm"] == [71.3,25.5]
assert b["cad"]["intercom_removed"] is True
assert m["design"]["intercom_removed"] is True
assert not any(k.startswith("intercom_") and k!="intercom_removed" for k in b["cad"])
assert not any(k.startswith("intercom_") and k!="intercom_removed" for k in m["design"])
assert b["cad"]["pedestrian_door_groove_count"] == m["design"]["pedestrian_door_grooves"] == 5
assert b["cad"]["pedestrian_door_static_not_operable"] and m["design"]["pedestrian_door_is_non_operable_decor"]
assert b["cad"]["mailbox_white_inlay_wh_t_mm"] == m["design"]["mailbox_white_rectangle_wh_thickness_mm"] == [5.1,0.8,0.35]
assert b["cad"]["roof_side_flashings_count"] == m["design"]["roof_side_flashing_count"] == 2
assert b["cad"]["roof_side_flashings_rise_mm"] == m["design"]["roof_side_flashing_rise_mm"] == 0.55
assert b["cad"]["roof_front_drip_depth_height_mm"] == m["design"]["roof_front_drip_depth_height_mm"] == [0.55,0.7]
assert b["cad"]["mailbox_white_inlay_part"] == m["design"]["mailbox_white_rectangle_inlay_part"] == "14_insert_blanc_boite_lettres"
assert b["cad"]["internal_cable_riser_lips_z_mm"] == []
assert b["cad"]["internal_cable_riser_lips_count"] == m["design"]["cable_riser_lip_count"] == 0
assert b["cad"]["internal_cable_riser_cap_part_name"] == m["design"]["cable_riser_cover_part_name"] == "11_couvercle_goulotte_arriere"
assert b["cad"]["internal_cable_riser_cover_nominal_xyz_mm"] == m["design"]["cable_riser_cover_nominal_xyz_mm"] == [7.9,1.1,27.8]
assert b["cad"]["internal_cable_riser_cover_fit_each_side_mm"] == m["design"]["cable_riser_cover_fit_per_edge_mm"] == 0.2
assert b["cad"]["pcb_side_clip_count"] == m["design"]["attic_wio_side_clip_count"] == 2
assert b["cad"]["pcb_side_clip_post_x_mm"] == m["design"]["attic_wio_side_clip_x_posts_mm"] == [38.45,63.75]
assert b["cad"]["white_led_drawing_body_flange_d_mm"] == m["design"]["white_led_drawing_body_flange_d_mm"] == [5,5.9]
assert b["cad"]["white_led_drawing_head_length_mm"] == m["design"]["white_led_drawing_head_length_mm"] == 8.6
assert b["cad"]["white_led_drawing_lead_length_nominal_tolerance_mm"] == m["design"]["white_led_drawing_lead_length_nominal_tolerance_mm"] == [29,0.5]
assert b["cad"]["white_led_lower_insertion_flange_cavity_d_mm"] == m["design"]["white_led_holder_bore_d_mm"] == 6.5
assert b["cad"]["white_led_upper_lead_exit_d_mm"] == m["design"]["white_led_lead_exit_hole_d_mm"] == 4.4
assert b["cad"]["white_led_retention_stop_z_mm"] == m["design"]["white_led_holder_stop_z_mm"] == 45.2
assert b["cad"]["white_led_source_match_actual_BOM_part_confirmed"] is False
assert m["design"]["white_led_drawing_not_guaranteed_same_as_WCS101"] is True
# Single-version README: no old version sections or old garage depth.
assert b["cad"]["usb_c_breakout_published_lwh_mm"] == m["design"]["usb_c_breakout_vendor_lwh_mm"] == [21,15,4.5]
assert b["cad"]["usb_c_carrier_integrated_into"] == "02_socle_noir"
assert b["cad"]["usb_c_rear_aperture_wh_mm"] == m["design"]["usb_c_rear_slot_wh_mm"] == [10,4.2]
assert b["cad"]["usb_c_rear_aperture_z0_mm"] == m["design"]["usb_c_rear_slot_z0_mm"] == 9.45
assert b["cad"]["usb_c_port_only_reduced_aperture_provisional"] is True
assert m["design"]["usb_c_port_only_provisional_cut"] is True
assert b["cad"]["attic_rear_upper_wall_cutout_removed"] is True
assert m["design"]["upper_rear_attic_external_hole_removed"] is True
assert b["cad"]["internal_cable_riser_lips_z_mm"] == []
assert m["design"]["cable_riser_lip_count"] == 0
assert m["design"]["cable_riser_internal_rear_covered_straight_channel"] is True
assert b["cad"]["usb_c_49067_socket_face_position_confirmed"] is False
assert b["cad"]["usb_c_49067_CC_populated_confirmed"] is None
assert b["cad"]["usb_c_old_low_power_exit_replaced"] is True
assert "3V3 ONLY logic" in b["cad"]["usb_c_power_connection"]
assert b["cad"]["servo_mount_screw_head_diameter_mm"] is None
assert b["cad"]["servo_mount_screw_under_head_length_mm"] is None
assert b["cad"]["servo_official_oriented_xyz_mm"] == m["design"]["servo_official_oriented_xyz_mm"]
assert b["cad"]["servo_vendor_step_oriented_xyz_mm"] == m["design"]["servo_generic_step_oriented_xyz_mm"]
assert b["cad"]["servo_foot_pilot_hole_mm"] == 1.7
assert b["cad"]["servo_base_clearance_hole_mm"] == 2.3
assert b["cad"]["door_drive_disc_outer_diameter_mm"] == 12
assert b["cad"]["door_drive_disc_face_to_shaft_tip_gap_mm"] == 2.2
assert not m["design"]["horn_bolt_pattern_validated"]
assert b["cad"]["custom_horn_socket_d_depth_mm"] == m["design"]["custom_horn_socket_d_depth_mm"] == [4.,3.]
assert b["cad"]["custom_horn_disc_d_mm"] == m["design"]["custom_horn_disc_d_mm"] == 10.
assert b["cad"]["custom_horn_hub_d_mm"] == m["design"]["custom_horn_hub_d_mm"] == 7.
assert b["cad"]["custom_horn_disc_total_t_mm"] == m["design"]["custom_horn_disc_total_t_mm"] == [2.2,5.2]
assert hardware["core_total_eur"] == "23.43"
assert b["system_state"]["sensor_count"] == 1
assert "OPEN_SENSOR_PRESENT=0" in platform
assert "SINGLE_SENSOR_OPEN_ESTIMATE_MS=40000UL" in platform
assert "arduino-libraries/Servo" not in platform
assert "Servo.h" in firm and "#include <Servo.h>" in firm
assert "static constexpr uint8_t PIN_SERVO = D6" in firm
assert "static constexpr uint8_t PIN_INTERIOR_LED = D7" in firm
assert "static constexpr uint8_t PIN_AMBER_LED = D0" in firm
# Receiver calibration: inverted 90-degree stroke, five seconds each way.
# Match complete constant definitions (not comments or numeric prefixes).
receiver = firm.split("#else  // ROLE_RECEPTEUR", 1)[1]
def receiver_constant(name):
    match = re.search(r"^\s*static constexpr uint(?:8|32)_t\s+" + re.escape(name) +
                      r"\s*=\s*(\d+)\s*;", receiver, re.MULTILINE)
    assert match, ("Missing receiver constant", name)
    return int(match.group(1))

closed = receiver_constant("ANGLE_CLOSED")
opened = receiver_constant("ANGLE_OPEN")
open_ms = receiver_constant("OPEN_TRAVEL_MS")
close_ms = receiver_constant("CLOSE_TRAVEL_MS")
assert (closed, opened) == (90, 0), ("Servo calibration", closed, opened)
assert abs(opened - closed) == 90
assert (open_ms, close_ms) == (5000, 5000), ("Travel duration in ms", open_ms, close_ms)
assert "case STATE_MIDDLE: nextTarget = ANGLE_OPEN;" in receiver
assert "targetAngle == ANGLE_OPEN" in receiver
assert " / FULL_TRAVEL_DEG;" in receiver
assert "ANGLE_MIDDLE" not in receiver
assert receiver_constant("WATCHDOG_TIMEOUT_MS") == 8000
assert receiver_constant("RX_SILENCE_RECOVERY_MS") == 80000
assert receiver_constant("RX_RECOVERY_INTERVAL_MS") == 30000
assert receiver_constant("RADIO_ERROR_RETRY_MS") == 5000
assert receiver_constant("LINK_TIMEOUT_MS") == 150000
assert "NRF_WDT->TASKS_START = 1;" in receiver
assert "digitalRead(PIN_LORA_DIO1) == HIGH" in receiver
assert "Serial.dtr()" in receiver and "Serial.availableForWrite()" in receiver
assert "fatalRadio(" not in receiver
assert "feedReceiverWatchdog();" in receiver.split("void loop() {", 1)[1]
# Historical documents are removed; the four original BREP models remain.
assert len(list((root/"cad/refs").glob("*.brep.z.b64"))) == 4
assert "15_palonnier_rond_D10_hub_D4_P3" in s


# Public claims live in the appropriate English guide, not a version archive.
printing=(root/"docs/printing.md").read_text()
operation=(root/"docs/operation.md").read_text()
wiring=(root/"docs/wiring.md").read_text()
assembly=(root/"docs/assembly.md").read_text()
for name in ("hardware", "wiring", "printing", "assembly", "firmware", "operation", "gallery", "rights"):
    assert (root/f"docs/{name}.md").is_file()
    assert f"docs/{name}.md" in read
assert not list((root/"docs").glob("*_V*.md"))
for marker in ("105.6 × 85", "55 × 41.4 × 2.4", "0.30 per face", "62 / 78", "29 mm", "16.00 mm", "Ø3.2", "Ø3.8", "Ø2.3", "Ø1.7", "Ø12", "2 clips", "4 clips", "13 STL", "16 STEP", "4 coupons", "GTG502WWC", "Ø5.9", "2.54", "29 ± 0.5", "49067", "10 × 4.2", "7 × 7", "17 mm", "white rectangle", "Intercom removed", "15_palonnier_rond_D10_hub_D4_P3"):
    assert marker in printing, ("CAD guide missing",marker)
for marker in ("5 s", "90°", "0°", "8 s", "80 s", "30 s", "5 s", "150 s", "no authentication", "estimated"):
    assert marker in operation.lower() or marker in read.lower(), marker
for marker in ("5.1 kΩ", "CC1", "CC2", "100 kΩ", "4.7 kΩ", "680 Ω", "330 Ω", "Never configure D0 OUTPUT HIGH"):
    assert marker in wiring, marker
assert "unloaded" in assembly and "no modeled spline" in assembly
assert "SAS308" in read and "not a safety" in read.lower()
rights = (root/"docs/rights.md").read_text()
assert "# Licensing" in rights and "CC BY-SA 4.0" in rights and "MIT" in rights
assert "excluded from both MIT and CC BY-SA 4.0" in rights
assert "CAD Python is an explicit exception" in rights
assert (root/"LICENSE").is_file() and (root/"LICENSE-CC-BY-SA-4.0").is_file()
# Keep documented filenames tied to executable generator, without importing CAD.
import ast
module = ast.parse(s)
printable_node = next(n.value for n in module.body if isinstance(n, ast.Assign)
                      and any(isinstance(t, ast.Name) and t.id == "PRINTABLE" for t in n.targets))
assert isinstance(printable_node, ast.Dict)
assert len(printable_node.keys) == 13
for key in printable_node.keys:
    assert isinstance(key, ast.Constant)
    assert isinstance(key.value, str)
    assert key.value in printing, ("Missing printable filename", key.value)
for pointer in (b["cad"]["technical_dimension_document"],):
    assert (root/pointer).is_file()
assert not re.search(r"^#{1,6} .*\bV(?:1[0-5]|[1-9])\b", read, re.MULTILINE)
assert "13 STL" in cadread and "16 STEP" in cadread and "4 coupons" in cadread
print("PASS geometry/data/firmware invariants and current English public guides; no hardware qualification")
