# Wallpaper Layout Visualizer

Interactive browser-based tool for positioning text and QR codes on device wallpapers for provisioning and branding workflows.

## Overview

This tool provides a WYSIWYG editor for designing wallpaper layouts with text and QR code positioning. It's designed to work alongside device provisioning scripts and allows you to visualize and export positioning configurations.

## Features

- **Live Preview**: Real-time visualization of text and QR code positioning
- **Device Presets**: iPad, iPad Pro, iPhone configurations with correct resolutions
- **Flexible Controls**:
  - Text positioning (horizontal/vertical percentages)
  - Font size selection (tiny to xlarge)
  - Color picker for text
  - QR code toggle and positioning
  - Custom sample data input
- **Export Configuration**: Copy settings as JSON for use in branding scripts
- **Grid Overlay**: 10% increment grid for precise alignment
- **Visual Feedback**: Real-time bounding boxes and position indicators

## Usage

### Quick Start

```bash
open wallpaper_visualizer.html
```

Or simply double-click the HTML file to open it in your default browser.

### Workflow

1. **Select Device Preset** - Choose iPad, iPad Pro, or iPhone (or enter custom dimensions)
2. **Position Elements** - Use percentage sliders to adjust text positions
3. **Configure QR Code** - Toggle on/off and adjust positioning
4. **Test with Real Data** - Edit sample data fields to see realistic content
5. **Export Settings** - Click "Export Configuration" to copy JSON for branding scripts

## Configuration Format

The tool uses a percentage-based positioning system:

```javascript
{
  "field_name": {
    "x": 50,        // Horizontal position (0-100, 50 = center)
    "y": 35,        // Vertical position (0-100, 50 = center)
    "size": "medium" // Font size: tiny, small, medium, large, xlarge
  }
}
```

## Device Presets

| Device | Resolution | Aspect Ratio |
|--------|-----------|-------------|
| iPad | 1536 x 2048 | 3:4 |
| iPad Pro | 2048 x 2732 | 3:4 |
| iPhone | 1170 x 2532 | 9:19.5 |

## Text Fields

The tool supports positioning for:
- **instruction** - Setup instructions (typically above QR code)
- **serial** - Device serial number
- **setup_role** - User role (Nurse, Doctor, etc.)
- **username** - Login username
- **model_os** - Device model and OS version
- **building** - Physical location
- **department** - Department assignment

## Integration with Branding Scripts

Export configurations can be directly used in:
- `Brander Re-Refactored.py`
- `JNL iPad Refactored.py`
- Other wallpaper generation scripts

Simply copy the exported JSON and paste into your script's configuration section.

## Tips for Best Results

- **Use the grid** - The 10% grid helps maintain consistent spacing
- **Test with long text** - Use longest expected values to check for overlaps
- **Center-align by default** - 50% horizontal positioning works for most fields
- **Mind the QR code** - Position text to avoid QR code overlap
- **iOS safe areas** - Keep important content away from edges (especially bottom 10% for home indicator)
- **Baseline font sizing** - Use 'medium' as your baseline, adjust others relative to it

## Browser Compatibility

Works in all modern browsers:
- Chrome/Edge
- Safari
- Firefox

No installation or dependencies required.

## Files

- `wallpaper_visualizer.html` - Main interactive tool
- `wallpaper_visualizer_old.py` - Legacy Python version (deprecated)
