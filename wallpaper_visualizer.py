#!/usr/bin/python3
"""
Wallpaper Layout Visualizer
Creates a wireframe preview of text positioning for the branding script
"""
from PIL import Image, ImageDraw, ImageFont
import sys

##########################################################################################
# CONFIGURATION - Copy your settings here to visualize
##########################################################################################

# Text positioning (horizontal%, vertical%) - from your script
TEXT_LAYOUT = {
    'instruction':   (50, 35, 'medium'),  # Above QR code (only shows when setup_role is null)
    'serial':        (50, 59, 'small'),
    'setup_role':    (50, 66, 'medium'),
    'username':      (50, 71, 'medium'),
    'model_os':      (50, 63, 'small'),
    'building':      (50, 70, 'medium'),
    'department':    (50, 75, 'medium'),
}

# Font sizes
FONT_SIZES = {
    'tiny': 50,
    'small': 60,
    'medium': 70,
    'large': 80,
    'xlarge': 90,
}

# Text color
TEXT_COLOR = (5, 106, 230)

# QR Code settings
QR_CODE_ENABLED = False
QR_POSITION_X = 35  # Horizontal position: 50 = center, <50 = left, >50 = right
QR_POSITION_Y = 50  # Vertical position: 50 = center, <50 = up, >50 = down
QR_SIZE = 200  # Approximate QR code size in pixels

# Canvas size (typical iPad resolution)
CANVAS_WIDTH = 2048
CANVAS_HEIGHT = 2732

# Sample data to display
SAMPLE_DATA = {
    'instruction': 'Scan QR Code to Setup',
    'serial': 'C02ABC123XYZ',
    'setup_role': 'Nurse',
    'username': 'john.doe',
    'model_os': 'iPad Pro iOS 16.5',
    'building': 'Main Hospital',
    'department': 'Emergency',
}

##########################################################################################
# Visualization Functions
##########################################################################################

def create_wireframe():
    """Create a wireframe visualization of the layout."""
    # Create white canvas
    img = Image.new('RGB', (CANVAS_WIDTH, CANVAS_HEIGHT), 'white')
    draw = ImageDraw.Draw(img)

    # Draw border
    draw.rectangle([(0, 0), (CANVAS_WIDTH-1, CANVAS_HEIGHT-1)], outline='black', width=5)

    # Draw grid lines (10% increments)
    grid_color = (200, 200, 200)
    for i in range(0, 101, 10):
        # Vertical lines
        x = int(CANVAS_WIDTH * i / 100)
        draw.line([(x, 0), (x, CANVAS_HEIGHT)], fill=grid_color, width=1)
        # Horizontal lines
        y = int(CANVAS_HEIGHT * i / 100)
        draw.line([(0, y), (CANVAS_WIDTH, y)], fill=grid_color, width=1)

    # Draw center lines (more prominent)
    draw.line([(CANVAS_WIDTH//2, 0), (CANVAS_WIDTH//2, CANVAS_HEIGHT)], fill='gray', width=3)
    draw.line([(0, CANVAS_HEIGHT//2), (CANVAS_WIDTH, CANVAS_HEIGHT//2)], fill='gray', width=3)

    # Try to load a font, fall back to default
    try:
        label_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 40)
        position_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 30)
    except:
        label_font = ImageFont.load_default()
        position_font = ImageFont.load_default()

    # Load fonts for text sizing
    fonts = {}
    for name, size in FONT_SIZES.items():
        try:
            fonts[name] = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", size)
        except:
            fonts[name] = label_font

    # Draw QR code placeholder if enabled
    if QR_CODE_ENABLED:
        qr_x = int((CANVAS_WIDTH - QR_SIZE) * (QR_POSITION_X / 100.0))
        qr_y = int((CANVAS_HEIGHT - QR_SIZE) * (QR_POSITION_Y / 100.0))
        draw.rectangle(
            [(qr_x, qr_y), (qr_x + QR_SIZE, qr_y + QR_SIZE)],
            outline='red',
            width=3
        )
        # Label the QR code
        draw.text((qr_x + QR_SIZE//2 - 50, qr_y + QR_SIZE//2 - 20),
                  "QR CODE", fill='red', font=label_font)
        draw.text((qr_x + QR_SIZE//2 - 80, qr_y + QR_SIZE + 10),
                  f"({QR_POSITION_X}%, {QR_POSITION_Y}%)", fill='red', font=position_font)

    # Draw text elements
    for field, (x_percent, y_percent, font_key) in TEXT_LAYOUT.items():
        text = SAMPLE_DATA.get(field, f'[{field}]')
        if not text or text == '':
            text = f'[{field}]'

        font = fonts.get(font_key, fonts['medium'])

        # Calculate position
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        x = int((CANVAS_WIDTH - text_width) * (x_percent / 100.0))
        y = int((CANVAS_HEIGHT - text_height) * (y_percent / 100.0))

        # Draw the actual text
        draw.text((x, y), text, fill=TEXT_COLOR, font=font)

        # Draw bounding box
        draw.rectangle(
            [(x, y), (x + text_width, y + text_height)],
            outline='blue',
            width=2
        )

        # Draw position label
        label = f"{field}: ({x_percent}%, {y_percent}%) size={font_key}"
        draw.text((x, y - 35), label, fill='blue', font=position_font)

        # Draw crosshair at position
        crosshair_size = 20
        draw.line([(x - crosshair_size, y), (x + crosshair_size, y)], fill='blue', width=2)
        draw.line([(x, y - crosshair_size), (x, y + crosshair_size)], fill='blue', width=2)

    # Add dimension labels
    draw.text((20, 20), f"Canvas: {CANVAS_WIDTH} x {CANVAS_HEIGHT}px", fill='black', font=label_font)
    draw.text((20, CANVAS_HEIGHT - 60), "Grid: 10% increments | Blue = Text | Red = QR Code",
              fill='black', font=position_font)

    return img


def main():
    """Generate and save the wireframe."""
    print("Generating wireframe visualization...")
    print(f"Canvas size: {CANVAS_WIDTH} x {CANVAS_HEIGHT}")
    print(f"QR Code enabled: {QR_CODE_ENABLED}")
    print(f"Text elements: {len(TEXT_LAYOUT)}")

    img = create_wireframe()

    # Save the wireframe
    output_file = '/Users/tim.knox/PycharmProjects/wallpaper_wireframe.png'
    img.save(output_file)
    print(f"\nWireframe saved to: {output_file}")
    print("\nLegend:")
    print("  - Gray grid = 10% increments")
    print("  - Blue boxes = Text positions with labels")
    print("  - Red box = QR code position (if enabled)")
    print("  - Crosshairs = Anchor points")

    # Try to open it
    try:
        import subprocess
        subprocess.run(['open', output_file])
        print("\nOpening wireframe...")
    except:
        print("\nPlease open the file manually to view.")


if __name__ == '__main__':
    main()
