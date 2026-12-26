# ----------------------------------------------------------------------
# rainbow, a terminal colorizer - https://github.com/nicoulaj/rainbow
# copyright (c) 2010-2018 rainbow contributors
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.
# ----------------------------------------------------------------------

import os
import shlex
import shutil


class PrintAliasesCommand:
    """Print shell aliases for the installed commands that have a config."""

    def __init__(self, paths=None):
        self.paths = paths or []

    def run(self):
        names = set()
        for path in self.paths:
            if path and os.path.isdir(path):
                for file in os.listdir(path):
                    if os.path.isfile(os.path.join(path, file)):
                        names.add(os.path.splitext(file)[0])
        for name in sorted(names):
            if shutil.which(name):
                print(f'alias {shlex.quote(name)}={shlex.quote(f"rainbow {shlex.quote(name)}")}')
        return 0
