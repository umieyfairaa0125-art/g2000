
# Fixma PIXMA G2000

Free diagnostic and maintenance research project
for Canon PIXMA G2000 printers.

## Project Goal

Develop a safe diagnostic application for Canon PIXMA
G2000, particularly for Support Code 5B00.

The project aims to investigate USB communication,
printer identification and waste ink counter maintenance.

## Printer Information

- Model: Canon PIXMA G2000
- Support Code: 5B00
- LED pattern: 7 alternating flashes
- USB Vendor ID: 04A9
- USB Product ID observed: 12FE
- Environment: Windows 11 ARM in Parallels Desktop

## Current Features

- USB device detection
- Printer identification profile
- Windows printer queue diagnostics
- Waste counter status reporting
- Safe reset-operation blocking

## Verified Service Information

According to the Canon G1000/G2000/G3000
Service Manual (QY8-13EX-040):

1. Clear Ink Counter is used for ink absorber
   counter resetting after replacement of the
   complete Main Absorber Kit.

2. Ink Absorber Counter is a separate adjustment
   used to set the actual absorbed ink amount
   in EEPROM in specified repair situations.

3. These two operations must not be confused.

## Current Limitations

- Waste counter reading is not implemented.
- Reset protocol has not been independently verified.
- No EEPROM writes are performed.
- No undocumented USB commands are sent.
- Reset success must be verified using printer data.

## Safety

Always inspect and service the physical ink absorber
before attempting any counter reset.

Never report a successful reset unless the printer
counter has been independently verified.

## Development Roadmap

- [x] USB device detection
- [x] G2000 model profile
- [x] Windows printer diagnostics
- [x] Waste counter module skeleton
- [ ] Verified USB communication
- [ ] Waste counter read research
- [ ] Verified reset implementation
- [ ] Post-reset verification

## Disclaimer

This is an independent research project.
It is not an official Canon product or service tool.
