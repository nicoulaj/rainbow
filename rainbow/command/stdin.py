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


import codecs
import os
import sys

from rainbow.ansi import ANSI_RESET_ALL
from rainbow.transformer import IdentityTransformer


class STDINCommand:
    """Transform the standard input, or copy it as is if the transformer is None."""

    def __init__(self, transformer=IdentityTransformer(), encoding=sys.getdefaultencoding()):
        self.transformer = transformer
        self.encoding = encoding

    def run(self):

        stdin_fd = sys.stdin.fileno()
        stdout_fd = sys.stdout.fileno()

        if self.transformer is None:
            try:
                while data := os.read(stdin_fd, 65536):
                    os.write(stdout_fd, data)
                return 0
            except KeyboardInterrupt:
                return 1

        # Do not use a buffered reader, it would delay the lines until its buffer is full.
        decoder = codecs.getincrementaldecoder(self.encoding)('replace')
        buffer = ''
        try:
            while True:
                data = os.read(stdin_fd, 65536)
                lines = (buffer + decoder.decode(data, final=not data)).splitlines(keepends=True)
                # The last line can be incomplete.
                buffer = lines.pop() if data and lines and lines[-1].splitlines() == [lines[-1]] else ''
                for line in lines:
                    os.write(stdout_fd, self.transformer.transform(line).encode(self.encoding, 'replace'))
                if not data:
                    return 0
        except KeyboardInterrupt:
            return 1
        finally:
            os.write(stdout_fd, ANSI_RESET_ALL.encode(self.encoding, 'replace'))
