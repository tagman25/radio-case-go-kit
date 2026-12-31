# Radio Case Go-Kit

3D printable mounting brackets for an Icom IC-7110 (base + head) and LDG AT-200 ProII auto tuner in an Apache 4800 hard case.

## Files
The STL files are stored as base64 (`.stl.b64`) so they can be committed as text. Run the decoder:

```bash
python3 decode_stls.py
```

This produces:
- `rf_fixed_cradle_velcro.stl` - Fixed cradle for the IC-7110 RF/base unit with Velcro strap slots (open at rear for connectors)
- `tuner_hinge_base_final.stl` - Base plate with hinge and velcro slots for the tuner
- `tuner_tilt_plate_final.stl` - Tilt plate for the tuner (angles front up ~30-35°)
- `head_lid_mount_plate.stl` - Plate that mounts to the rear of the IC-7110 control head (1/4-20 + AMPS holes) and hinges to the case lid

## Notes
- Designed for PETG or stronger filament
- Hinge pins: M3 bolts or printed pins (3.3 mm holes)
- Both RF unit and tuner use Velcro straps for lockdown during transport
- Head uses factory rear mounting points
- Screen protected by folding into lid foam when case is closed
- Mount all brackets from the inside only (VHB tape or adhesive) to preserve waterproof seal

Dimensions based on published specs. Test fit and adjust as needed once you have the actual hardware.

Repo: https://github.com/tagman25/radio-case-go-kit
