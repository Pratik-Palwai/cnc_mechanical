; Airfoil: house.txt
; Root chord: 200 mm | Wing span: 304.79999999999995 mm
; Outboard chord: 200 mm | Outboard offset: 0 mm
; Requested feedrate: 60 mm/min | Chord height: 15 mm

G21 ; Set units to millimeters
G90 ; Activate absolute coordinate system mode

G1 X0.0 Y15.0 A0.0 Z15.0 F400

G93 ; Activate inverse time feed mode

G1 X0.0 Y135.0 A0.0 Z135.0 F0.5
G1 X70.0 Y135.0 A70.0 Z135.0 F0.857143
G1 X100.0 Y195.0 A100.0 Z195.0 F0.894427
G1 X130.0 Y135.0 A130.0 Z135.0 F0.894427
G1 X200.0 Y135.0 A200.0 Z135.0 F0.857143
G1 X200.0 Y15.0 A200.0 Z15.0 F0.5
G1 X0.0 Y15.0 A0.0 Z15.0 F0.3

G94 ; Return to units/mm motion mode
