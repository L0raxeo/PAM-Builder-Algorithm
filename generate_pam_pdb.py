#!/usr/bin/env python3

def get_monomer_count():
    while True:
        try:
            num_monomers = int(input("Enter the number of monomers in the PAM polymer: "))
            if num_monomers <= 0:
                print("Please enter a positive integer.")
                continue
            return num_monomers
        except ValueError:
            print("Please enter a valid integer.")

def build_column_1(total_atoms):
    column_1 = []
    for i in range(total_atoms):
        column_1.append("ATOM")
    return column_1

def build_column_2(total_atoms):
    column_2 = []
    for i in range(total_atoms):
        atom_number = i + 1
        atom_number_str = str(atom_number)
        spaces_needed = 7 - len(atom_number_str)
        formatted_number = " " * spaces_needed + atom_number_str
        column_2.append(formatted_number)
    return column_2

def build_column_3(total_atoms):
    atom_pattern = ['H', 'H', 'C', 'H', 'H', 'N', 'H', 'C', 'O', 'C', 'H', 'C', 'H', 'C', 'H', 'H', 'C', 'N', 'H', 'O']

    atom_counters = {}
    # Initialize H counter to 1 to account for the special H1 atom at the beginning
    atom_counters['H'] = 1
    column_3 = []

    for i in range(total_atoms):
        pattern_index = i % 20
        atom_type = atom_pattern[pattern_index]

        if atom_type not in atom_counters:
            atom_counters[atom_type] = 0
        atom_counters[atom_type] += 1

        atom_name = atom_type + str(atom_counters[atom_type])

        if len(atom_name) >= 4:
            formatted_atom_name = " " + atom_name + " "
        elif len(atom_name) == 3:
            formatted_atom_name = "  " + atom_name + " "
        else:
            formatted_atom_name = "  " + atom_name + "  "

        column_3.append(formatted_atom_name)

    return column_3

def build_column_5(total_atoms):
    column_5 = []
    for i in range(total_atoms):
        column_5.append("     1")
    return column_5

def build_column_6(total_atoms):
    column_6 = []

    # Base pattern for x-coordinates based on the example file
    base_x_coords = [
        -12.733, -12.712, -12.704, -11.518, -11.507, -11.502, -11.479, -11.477, -11.469, -11.453,
        -10.212, -10.177, -10.152, -8.872, -8.827, -8.800, -8.775, -8.770, -8.701, -8.694
    ]

    for i in range(total_atoms):
        pattern_index = i % 20
        monomer_number = i // 20

        # Calculate the offset for each monomer
        monomer_offset = monomer_number * 5.200  # Distance between monomers

        x_coord = base_x_coords[pattern_index] + monomer_offset

        x_coord_str = f"{x_coord:.3f}"
        spaces_needed = 12 - len(x_coord_str)
        formatted_x = " " * spaces_needed + x_coord_str
        column_6.append(formatted_x)

    return column_6

def build_column_7(total_atoms):
    base_pattern = [-0.319, 1.461, 0.464, -2.015, -0.246, -1.100, 1.131, -1.028, -2.059,
                    0.314, 1.459, 0.478, -0.315, 0.398, 3.071, -0.605, 1.471, 2.781,
                    3.510, 1.153]
    drift_per_cycle = -0.004

    column_7 = []

    for i in range(total_atoms):
        position_in_pattern = i % 20
        cycle_number = i // 20

        total_drift = drift_per_cycle * cycle_number
        y_coord = base_pattern[position_in_pattern] + total_drift

        y_coord_str = f"{y_coord:.3f}"
        spaces_needed = 8 - len(y_coord_str)
        formatted_y = " " * spaces_needed + y_coord_str
        column_7.append(formatted_y)

    return column_7

def build_column_8(total_atoms):
    base_pattern = [
        -2.034, -1.735, -1.246, 2.157, 2.258, 1.682, 0.382, 0.330,
        -0.327, -0.372, -1.753, -1.229, -2.009, -0.415, -0.689,
        0.061, 0.639, 0.298, 1.024, 1.816
    ]

    column_8 = []

    for i in range(total_atoms):
        cycle_number = i // 20
        position_in_cycle = i % 20

        z_coord = base_pattern[position_in_cycle] - (0.002 * cycle_number)

        z_coord_str = f"{z_coord:.3f}"
        spaces_needed = 8 - len(z_coord_str)
        formatted_z = " " * spaces_needed + z_coord_str
        column_8.append(formatted_z)

    return column_8

def build_column_9(total_atoms):
    column_9 = []
    for i in range(total_atoms):
        column_9.append("  1.00")
    return column_9

def build_column_10(total_atoms):
    column_10 = []
    for i in range(total_atoms):
        column_10.append("  0.00")
    return column_10

def build_column_11(total_atoms):
    atom_pattern = ['H', 'H', 'C', 'H', 'H', 'N', 'H', 'C', 'O', 'C', 'H', 'C', 'H', 'C', 'H', 'H', 'C', 'N', 'H', 'O']
    column_11 = []
    for i in range(total_atoms):
        pattern_index = i % 20
        atom_letter = atom_pattern[pattern_index]
        column_11.append("           " + atom_letter)
    return column_11

def write_pdb_file(filename, num_monomers):
    total_atoms = num_monomers * 10

    column_1 = build_column_1(total_atoms)
    column_2 = build_column_2(total_atoms)
    column_3 = build_column_3(total_atoms)
    column_5 = build_column_5(total_atoms)
    column_6 = build_column_6(total_atoms)
    column_7 = build_column_7(total_atoms)
    column_8 = build_column_8(total_atoms)
    column_9 = build_column_9(total_atoms)
    column_10 = build_column_10(total_atoms)
    column_11 = build_column_11(total_atoms)

    with open(filename, 'w') as f:
        # Write the special H atom first
        special_h_line = "ATOM      1  H1  PAM     1     -13.618   0.377  -0.620  1.00  0.00           H"
        f.write(special_h_line + '\n')

        # Write the normal pattern atoms with adjusted numbering
        for i in range(total_atoms):
            atom_number = i + 2  # Start from 2 since H1 is already used
            atom_number_str = str(atom_number)
            spaces_needed = 7 - len(atom_number_str)
            formatted_number = " " * spaces_needed + atom_number_str

            line = column_1[i] + formatted_number + column_3[i] + "PAM" + column_5[i] + column_6[i] + column_7[i] + column_8[i] + column_9[i] + column_10[i] + column_11[i]
            f.write(line + '\n')

        # Write the extra H atom at the end
        final_atom_number = total_atoms + 2  # After all pattern atoms
        final_atom_number_str = str(final_atom_number)
        spaces_needed = 7 - len(final_atom_number_str)
        formatted_final_number = " " * spaces_needed + final_atom_number_str

        # Calculate the next H atom number by counting H atoms in the pattern
        # Start with 1 to account for the special H1 atom at the beginning
        atom_pattern = ['H', 'H', 'C', 'H', 'H', 'N', 'H', 'C', 'O', 'C', 'H', 'C', 'H', 'C', 'H', 'H', 'C', 'N', 'H', 'O']
        h_count = 1  # Start with 1 for the special H1 atom
        for i in range(total_atoms):
            pattern_index = i % 20
            if atom_pattern[pattern_index] == 'H':
                h_count += 1

        # The extra H atom gets the next H number
        next_h_number = h_count + 1
        extra_h_name = "H" + str(next_h_number)

        if len(extra_h_name) >= 4:
            formatted_extra_h_name = " " + extra_h_name + " "
        elif len(extra_h_name) == 3:
            formatted_extra_h_name = "  " + extra_h_name + " "
        else:
            formatted_extra_h_name = "  " + extra_h_name + "  "

        # Calculate coordinates for the extra H atom relative to the last O atom
        # Find the last O atom in the pattern (last atom should be O based on pattern)
        last_atom_index = total_atoms - 1

        # Calculate the last O atom's coordinates using the same algorithms
        # X-coordinate for last O atom
        base_x_coords = [
            -12.733, -12.712, -12.704, -11.518, -11.507, -11.502, -11.479, -11.477, -11.469, -11.453,
            -10.212, -10.177, -10.152, -8.872, -8.827, -8.800, -8.775, -8.770, -8.701, -8.694
        ]
        last_pattern_index = last_atom_index % 20
        last_monomer_number = last_atom_index // 20
        last_monomer_offset = last_monomer_number * 5.200
        last_o_x = base_x_coords[last_pattern_index] + last_monomer_offset

        # Y-coordinate for last O atom
        base_y_pattern = [-0.319, 1.461, 0.464, -2.015, -0.246, -1.100, 1.131, -1.028, -2.059,
                          0.314, 1.459, 0.478, -0.315, 0.398, 3.071, -0.605, 1.471, 2.781,
                          3.510, 1.153]
        drift_per_cycle = -0.004
        last_position_in_pattern = last_atom_index % 20
        last_cycle_number = last_atom_index // 20
        last_total_drift = drift_per_cycle * last_cycle_number
        last_o_y = base_y_pattern[last_position_in_pattern] + last_total_drift

        # Z-coordinate for last O atom
        base_z_pattern = [
            -2.034, -1.735, -1.246, 2.157, 2.258, 1.682, 0.382, 0.330,
            -0.327, -0.372, -1.753, -1.229, -2.009, -0.415, -0.689,
            0.061, 0.639, 0.298, 1.024, 1.816
        ]
        last_z_cycle_number = last_atom_index // 20
        last_o_z = base_z_pattern[last_position_in_pattern] - (0.002 * last_z_cycle_number)

        # Calculate extra H atom position relative to last O atom with fixed offset
        x_coord = last_o_x + 0.687
        y_coord = last_o_y - 0.651
        z_coord = last_o_z - 2.922

        # Format coordinates
        x_coord_str = f"{x_coord:.3f}"
        y_coord_str = f"{y_coord:.3f}"
        z_coord_str = f"{z_coord:.3f}"

        spaces_needed_x = 12 - len(x_coord_str)
        spaces_needed_y = 8 - len(y_coord_str)
        spaces_needed_z = 8 - len(z_coord_str)

        formatted_x = " " * spaces_needed_x + x_coord_str
        formatted_y = " " * spaces_needed_y + y_coord_str
        formatted_z = " " * spaces_needed_z + z_coord_str

        extra_h_line = "ATOM" + formatted_final_number + formatted_extra_h_name + "PAM     1" + formatted_x + formatted_y + formatted_z + "  1.00  0.00           H"
        f.write(extra_h_line + '\n')

def main():
    num_monomers = get_monomer_count()
    filename = f"PAM-{num_monomers}.pdb"

    write_pdb_file(filename, num_monomers)

    print(f"Generated PDB file: {filename}")

if __name__ == "__main__":
    main()