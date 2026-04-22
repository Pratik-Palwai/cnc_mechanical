; Airfoil: house.txt
; Root chord: 450 mm | Wing span: 304.79999999999995 mm
; Outboard chord: 450 mm | Outboard offset: 0 mm
; Requested feedrate: 80 mm/min | Chord height: 15 mm

G21 ; Set units to millimeters
G90 ; Activate absolute coordinate system mode

G1 X0.0 Y15.0 A0.0 Z15.0 F400

G93 ; Activate inverse time feed mode

G1 X0.0 Y285.0 A0.0 Z285.0 F0.296296
G1 X157.5 Y285.0 A157.5 Z285.0 F0.507937
G1 X225.0 Y420.0 A225.0 Z420.0 F0.530031
G1 X292.5 Y285.0 A292.5 Z285.0 F0.530031
G1 X450.0 Y285.0 A450.0 Z285.0 F0.507937
G1 X450.0 Y15.0 A450.0 Z15.0 F0.296296
G1 X0.0 Y15.0 A0.0 Z15.0 F0.177778

G94 ; Return to units/mm motion mode
