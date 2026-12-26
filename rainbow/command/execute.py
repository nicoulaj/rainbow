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
import errno
import os
import pty
import re
import signal
import subprocess
import sys
from select import select

from rainbow import LOGGER
from rainbow.ansi import ANSI_RESET_ALL
from rainbow.transformer import IdentityTransformer

NEW_LINE = re.compile('\n|\r\n')

# How long to wait for the end of a line before displaying its beginning, in seconds.
PARTIAL_LINE_DELAY = 0.02


class LineWriter:
    """Write transformed lines, including incomplete ones such as prompts."""

    def __init__(self, fd, transformer, encoding):
        self.fd = fd
        self.transformer = transformer
        self.encoding = encoding
        # Characters can be split between two reads.
        self.decoder = codecs.getincrementaldecoder(encoding)('replace')
        self.displayed = ''  # Beginning of the current line, already displayed.
        self.pending = ''  # Rest of the current line, not displayed yet.

    def write(self, data, final=False):
        *lines, self.pending = NEW_LINE.split(self.pending + self.decoder.decode(data, final))
        for line in lines:
            self.write_text(line, '\n')
            self.displayed = ''

    def flush(self):
        if self.pending:
            self.write_text(self.pending)
            self.displayed += self.pending
            self.pending = ''

    def reset(self):
        self.flush()
        self.displayed = ''

    def write_text(self, text, end=''):
        if self.displayed and self.can_redraw():
            output = '\r' + self.transformer.transform(self.displayed + text)
        else:
            output = self.transformer.transform(text) if text or not self.displayed else ''
        os.write(self.fd, (output + end).encode(self.encoding, 'replace'))

    def can_redraw(self):
        """Going back to the beginning of the line is only possible on terminals, and if the line is not wrapped."""
        if not os.isatty(self.fd):
            return False
        # Some characters take two columns.
        width = len(self.displayed.expandtabs()) * (1 if self.displayed.isascii() else 2)
        return width < (os.get_terminal_size(self.fd).columns or 80)


class ExecuteCommand:
    """Run a command and transform its output, or copy it as is if the transformer is None."""

    def __init__(
        self,
        args,
        stdout_transformer=IdentityTransformer(),
        stderr_transformer=IdentityTransformer(),
        encoding=sys.getdefaultencoding(),
    ):
        self.args = args
        self.stdout_transformer = stdout_transformer
        self.stderr_transformer = stderr_transformer
        self.encoding = encoding

    def run(self):

        stdin_fd = sys.stdin.fileno()
        stdout_fd = sys.stdout.fileno()
        stderr_fd = sys.stderr.fileno()

        in_master, in_slave = pty.openpty() if sys.stdin.isatty() else os.pipe()
        out_master, out_slave = pty.openpty() if sys.stdout.isatty() else os.pipe()
        err_master, err_slave = pty.openpty() if sys.stderr.isatty() else os.pipe()

        try:
            p = subprocess.Popen(args=self.args, stdin=in_master, stdout=out_slave, stderr=err_slave)
        except OSError as e:
            for fd in (in_master, in_slave, out_master, out_slave, err_master, err_slave):
                os.close(fd)
            LOGGER.error('Could not execute "%s": %s', self.args[0], e.strerror)
            # Same exit codes as shells.
            return 127 if isinstance(e, FileNotFoundError) else 126

        readables = [stdin_fd, out_master, err_master]
        writables = {stdin_fd: in_slave, out_master: stdout_fd, err_master: stderr_fd}
        writers = {
            fd: LineWriter(writables[fd], transformer, self.encoding)
            for fd, transformer in ((out_master, self.stdout_transformer), (err_master, self.stderr_transformer))
            if transformer
        }

        try:
            os.close(out_slave)
            os.close(err_slave)
            while True:
                pending = any(writer.pending for writer in writers.values())
                ready = select(readables, [], [], PARTIAL_LINE_DELAY if pending else None)[0]
                for read_fd, writer in writers.items():
                    if read_fd not in ready:
                        writer.flush()
                for read_fd in ready:
                    try:
                        data = os.read(read_fd, 4096)
                    except OSError as e:
                        if e.errno != errno.EIO:
                            raise  # no cover
                        data = None
                    write_fd = writables[read_fd]
                    writer = writers.get(read_fd)
                    if writer:
                        writer.write(data or b'', final=not data)
                    elif data:
                        os.write(write_fd, data)
                    if data and read_fd == stdin_fd:
                        # The input is echoed, so the cursor has moved.
                        for writer in writers.values():
                            writer.reset()
                    if not data:
                        if read_fd == stdin_fd:
                            os.close(write_fd)
                        else:
                            if writer:
                                writer.flush()
                                os.write(write_fd, ANSI_RESET_ALL.encode(self.encoding, 'replace'))
                            os.close(read_fd)
                        readables.remove(read_fd)
                        if out_master not in readables and err_master not in readables:
                            return p.wait()
        except KeyboardInterrupt:
            for writer in writers.values():
                writer.flush()
            os.kill(p.pid, signal.SIGINT)
        return p.wait()
