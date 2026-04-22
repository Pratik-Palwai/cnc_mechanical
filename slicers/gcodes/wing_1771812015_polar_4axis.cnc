; Airfoil: house.txt
; Root chord: 200 mm | Wing span: 304.79999999999995 mm
; Outboard chord: 200 mm | Outboard offset: 0 mm
; Requested feedrate: 1000 mm/min | Chord height: 15 mm

G21 ; Set units to millimeters
G90 ; Activate absolute coordinate system mode

G1 X0.0 Y15.0 A0.0 Z15.0 F400

G93 ; Activate inverse time feed mode

G1 X0.0 Y135.0 A0.0 Z135.0 F8.333333
G1 X70.0 Y135.0 A70.0 Z135.0 F14.285714
G1 X100.0 Y195.0 A100.0 Z195.0 F14.90712
G1 X130.0 Y135.0 A130.0 Z135.0 F14.90712
G1 X200.0 Y135.0 A200.0 Z135.0 F14.285714
G1 X200.0 Y15.0 A200.0 Z15.0 F8.333333
G1 X0.0 Y15.0 A0.0 Z15.0 F5.0

G94 ; Return to units/mm motion mode
