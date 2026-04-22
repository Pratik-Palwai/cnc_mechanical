import airfoil_library

FILE_AIRFOIL = airfoil_library.root_dir + "airfoils\\house.txt"

CHORD_ROOT = 200 # mm
CHORD_OUTBOARD = CHORD_ROOT # mm
OUTBOARD_OFFSET = 0 # positive offset puts outboard foil behind leading foil (mm)
WING_SPAN = 12 * 25.4 # mm
DIHEDRAL = 0 # deg

FEEDRATE = 60 # mm/min
CHORD_HEIGHT = 15 # mm
ROOT_PLANE = 0 # 0 places root on XY tower, 1 places root on AZ tower
TOOLHEAD_DISTANCE = 36 * 25.4 # mm

if WING_SPAN > TOOLHEAD_DISTANCE:
    raise ValueError("Wing span is greater than toolhead distance")
halfspan = WING_SPAN / 2

dihedral_rad = DIHEDRAL * (airfoil_library.numpy.pi / 180)
dihedral_offset = halfspan * airfoil_library.numpy.sin(dihedral_rad)

output_file_path = airfoil_library.root_dir + "gcodes\\wing_" + airfoil_library.cur_time + "_polar_4axis.cnc"
gcode_file = open(output_file_path, "w")
file_extension = FILE_AIRFOIL.split(".")[-1]
file_name = FILE_AIRFOIL.split("\\")[-1]

points_airfoil = airfoil_library.readDat(dat_path=FILE_AIRFOIL)
points_root = []
points_outboard = []

for [x, y] in points_airfoil:
    points_root.append([1 - x, y])
    points_outboard.append([1 - x, y])

points_root = airfoil_library.setChord(airfoil_points=points_root, chord=CHORD_ROOT)
points_root = airfoil_library.applyOffset(airfoil_points=points_root, y_offset=CHORD_HEIGHT)
# points_root = airfoil_library.kerfOffset(points_root, 5)
# print("Root airfoil points:", points_root)

points_outboard = airfoil_library.setChord(airfoil_points=points_outboard, chord=CHORD_OUTBOARD)
points_outboard = airfoil_library.applyOffset(airfoil_points=points_outboard, x_offset=-OUTBOARD_OFFSET, y_offset=CHORD_HEIGHT)
points_outboard = airfoil_library.applyOffset(airfoil_points=points_outboard, y_offset=dihedral_offset)
# points_outboard = airfoil_library.kerfOffset(points_outboard, 5)
# print("Outboard airfoil points:", points_outboard)

points_opposite = []

for i in range(len(points_root)):
    outboard_point = [points_outboard[i][0], points_outboard[i][1], WING_SPAN]
    root_point = [points_root[i][0], points_root[i][1], 0]

    wire_vector = [outboard_point[i] - root_point[i] for i in range(len(outboard_point))]
    scalar = TOOLHEAD_DISTANCE / wire_vector[2]
    wire_vector = [i * scalar for i in wire_vector]

    opposite_point = [wire_vector[0] + root_point[0], wire_vector[1] + root_point[1]]
    points_opposite.append(opposite_point)

min_x = 0
for i in range(len(points_root)):
    min_x = min(points_root[i][0], points_opposite[i][0], min_x)

points_root = airfoil_library.applyOffset(airfoil_points=points_root, x_offset=-min_x)
points_opposite = airfoil_library.applyOffset(airfoil_points=points_opposite, x_offset=-min_x)

gcode_file.write("; Airfoil: " + file_name + "\n")
gcode_file.write("; Root chord: " + str(CHORD_ROOT) + " mm | Wing span: " + str(WING_SPAN) + " mm\n")
gcode_file.write("; Outboard chord: " + str(CHORD_OUTBOARD) + " mm | Outboard offset: " + str(OUTBOARD_OFFSET) + " mm\n")
gcode_file.write("; Requested feedrate: " + str(FEEDRATE) + " mm/min | Chord height: " + str(CHORD_HEIGHT) + " mm\n\n")

gcode_file.write(airfoil_library.gcodeHeader())

if ROOT_PLANE == 0:
    points_left = points_root
    points_right = points_opposite
elif ROOT_PLANE == 1:
    points_left = points_opposite
    points_right = points_root

[x_trailing, y_trailing] = [points_left[0][0], points_left[0][1]]
[a_trailing, z_trailing] = [points_right[0][0], points_right[0][1]]
gcode_file.write(airfoil_library.moveCommand(x_trailing, y_trailing, a_trailing, z_trailing, 400))
gcode_file.write("\n")

gcode_file.write("G93 ; Activate inverse time feed mode\n\n")

for i in range(1, len(points_left)):
    [x, y] = [points_left[i][0], points_left[i][1]]
    [a, z] = [points_right[i][0], points_right[i][1]]

    [x_p, y_p] = [points_left[i - 1][0], points_left[i - 1][1]]
    [a_p, z_p] = [points_right[i - 1][0], points_right[i - 1][1]]

    dt = airfoil_library.inverseTime(x_p, x, y_p, y, a_p, a, z_p, z, FEEDRATE, halfspan, TOOLHEAD_DISTANCE)

    gcode_file.write(airfoil_library.moveCommand(x, y, a, z, dt))

gcode_file.write("\n")
gcode_file.write("G94 ; Return to units/mm motion mode\n")

print("Wing g-code file:", output_file_path)

gcode_file.close()