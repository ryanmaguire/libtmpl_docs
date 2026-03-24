"""
################################################################################
#                                   LICENSE                                    #
################################################################################
#   This file is part of libtmpl_docs.                                         #
#                                                                              #
#   libtmpl_docs is free software: you can redistribute it and/or              #
#   modify it under the terms of the GNU General Public License as published   #
#   by the Free Software Foundation, either version 3 of the License, or       #
#   (at your option) any later version.                                        #
#                                                                              #
#   libtmpl_docs is distributed in the hope that it will be useful             #
#   but WITHOUT ANY WARRANTY# without even the implied warranty of             #
#   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the              #
#   GNU General Public License for more details.                               #
#                                                                              #
#   You should have received a copy of the GNU General Public License          #
#   along with libtmpl_docs.  If not, see <https://www.gnu.org/licenses/>.     #
################################################################################
#   Purpose:                                                                   #
#       Generates the libtmpl documentation from the source code.              #
################################################################################
#   Author: Ryan Maguire                                                       #
#   Date:   2026/02/10                                                         #
################################################################################
"""

# pylint: disable = invalid-name
import os

root_dir = "../libtmpl/src/"
include_root = "../libtmpl/include/inline/"
src_processed_root = "./src_processed/"
rst_root = "./src_rst/"

assembly_dirs = ["aarch64", "armv7l", "i386", "ppc64le", "x86_64"]

def process_file(input_path, output_path):
    """
        Read a file, strip headers/footers, trim lines,
        and save as processed text.
    """

    with open(input_path, 'r') as input_file_read:
        lines = input_file_read.readlines()

    # Find first occurrence of "DEFINED FUNCTIONS"
    start_index = next(
        (i for i, line in enumerate(lines) if "DEFINED FUNCTIONS" in line),
        None
    )

    if start_index is None:
        raise ValueError(f'"DEFINED FUNCTIONS" not found in {input_path}')

    # Delete everything before, this line, and the next line
    lines = lines[start_index + 2:]

    # Find first occurrence of "*/" and truncate everything after
    end_index = next((i for i, line in enumerate(lines) if "*/" in line), None)
    if end_index is not None:
        lines = lines[:end_index]

    # Trim 4 chars from start and 2 chars from end of each line.
    processed_lines = [line[4:-2] + '\n' for line in lines if len(line) > 6]

    # Ensure parent directories exist.
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Clean up filename.
    output_path = output_path.replace("_no_inline", "").replace("_math", "")

    with open(output_path, 'w') as output_file_write:
        output_file_write.writelines(processed_lines)

    print(f"Processed file saved to: {output_path}")

for dirpath, dirnames, filenames in os.walk(root_dir):

    for filename in filenames:

        input_file = os.path.join(dirpath, filename)
        rel_path = os.path.relpath(input_file, root_dir)

        if "_no_inline" in filename:
            filename = filename.replace("_no_inline", "")
            filename = filename.replace("_math", "")
            filename = os.path.splitext(filename)[0] + ".h"
            subdir = os.path.dirname(rel_path)
            input_file = os.path.join(include_root, subdir, filename)

        output_file = os.path.join(src_processed_root, os.path.splitext(rel_path)[0] + ".txt")
        os.makedirs(os.path.dirname(output_file), exist_ok=True)

        try:
            process_file(input_file, output_file)
        except Exception as e:
            print(f"Skipping {input_file}: {e}")

for dirpath, dirnames, filenames in os.walk(src_processed_root):

    for filename in filenames:

        if not filename.endswith(".txt"):
            continue

        txt_file_path = os.path.join(dirpath, filename)
        rel_path = os.path.relpath(txt_file_path, src_processed_root)
        rst_file_path = os.path.join(rst_root, os.path.splitext(rel_path)[0] + ".rst")
        os.makedirs(os.path.dirname(rst_file_path), exist_ok=True)

        relative_path_to_txt = os.path.relpath(
            txt_file_path,
            os.path.dirname(rst_file_path)
        ).replace("\\", "/")

        base_name = os.path.splitext(filename)[0]
        display_name = base_name

        stars = "*" * len(display_name)

        with open(rst_file_path, "w") as f:
            f.write(f"{stars}\n{display_name}\n{stars}\n")
            f.write(f".. literalinclude:: {relative_path_to_txt}\n")
            f.write("    :language: text\n")

        print(f"Created RST: {rst_file_path} -> {relative_path_to_txt}")

for dirpath, dirnames, filenames in os.walk(rst_root):

    for subdir in dirnames:

        if subdir == "auxiliary":
            continue

        subdir_path = os.path.join(dirpath, subdir)
        index_file_path = os.path.join(subdir_path, "index.rst")
        os.makedirs(subdir_path, exist_ok=True)

        if subdir == "assembly":
            with open(index_file_path, "w") as f:
                f.write(
                    "********\n"
                    "Assembly\n"
                    "********\n\n"
                    ".. toctree::\n"
                    "   :maxdepth: 1\n\n"
                    "   aarch64/index.rst\n"
                    "   armv7l/index.rst\n"
                    "   i386/index.rst\n"
                    "   ppc64le/index.rst\n"
                    "   x86_64/index.rst\n"
                )
            print("Wrote SPECIAL assembly/index.rst")
            continue

        if subdir not in assembly_dirs:
            dir_display_name = subdir.replace("_", " ").title()
        else:
            dir_display_name = subdir

        stars = "*" * len(dir_display_name)

        lines = [
            f"{stars}\n",
            f"{dir_display_name}\n",
            f"{stars}\n\n",
            "Functions\n",
            "=========\n\n",
            ".. toctree::\n",
            "   :glob:\n",
            "   :maxdepth: 1\n\n",
            "   tmpl_*\n\n"
        ]

        auxiliary_path = os.path.join(subdir_path, "auxiliary")

        if os.path.isdir(auxiliary_path):
            lines += [
                "Auxiliary\n",
                "=========\n\n",
                ".. toctree::\n",
                "   :glob:\n",
                "   :maxdepth: 1\n\n",
                "   auxiliary/*\n"
            ]

        with open(index_file_path, "w") as f:
            f.writelines(lines)

        print(f"Created index.rst in {subdir_path}")
