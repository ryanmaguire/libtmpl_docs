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
#       Configuration file for generating the libtmpl documentation.           #
################################################################################
#                                 DEPENDENCIES                                 #
################################################################################
#   Author: Ryan Maguire                                                       #
#   Date:   2026/02/10                                                         #
################################################################################
"""

# pylint: disable = invalid-name
# pylint: disable = redefined-builtin

project = 'libtmpl'
copyright = '2026, Ryan Maguire'
author = 'Ryan Maguire'
release = '1.0'
extensions = []
templates_path = ['_templates']
exclude_patterns = []
html_theme = 'alabaster'
html_static_path = ['_static']
html_css_files = ['custom.css']
