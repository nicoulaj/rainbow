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
import select
import signal
import subprocess
import sys
from textwrap import dedent
from threading import Timer

import pytest

from rainbow import ansi
from rainbow.command.stdin import STDINCommand
from tests.test_utils import (
    stdin_empty_all_variants,
    stdin_from_file_all_variants,
    stdin_from_string_all_variants,
    stdin_pipe,
)


@pytest.mark.parametrize('stdin', stdin_empty_all_variants(), ids=str)
def test_empty(capfd, stdin):
    with stdin:
        assert STDINCommand().run() == 0
        out, err = capfd.readouterr()
        assert out == ansi.ANSI_RESET_ALL
        assert err == ''


@pytest.mark.parametrize('stdin', stdin_from_string_all_variants('line\n'), ids=str)
def test_one_line(capfd, stdin):
    with stdin:
        assert STDINCommand().run() == 0
        out, err = capfd.readouterr()
        assert out == 'line\n' + ansi.ANSI_RESET_ALL
        assert err == ''


@pytest.mark.parametrize('stdin', stdin_from_string_all_variants('line1\nline2\n'), ids=str)
def test_several_lines(capfd, stdin):
    with stdin:
        assert STDINCommand().run() == 0
        out, err = capfd.readouterr()
        assert out == 'line1\nline2\n' + ansi.ANSI_RESET_ALL
        assert err == ''


def test_interrupted(capfd):
    with stdin_pipe():
        Timer(1.0, os.kill, [os.getpid(), signal.SIGINT]).start()
        assert STDINCommand().run() == 1
        out, err = capfd.readouterr()
        assert out == ansi.ANSI_RESET_ALL
        assert err == ''


@pytest.mark.parametrize('stdin', stdin_from_file_all_variants('tests/data/UTF-8-test.txt'), ids=str)
def test_malformed_utf8(stdin):
    with stdin:
        assert STDINCommand().run() == 0


@pytest.mark.parametrize('stdin', stdin_from_file_all_variants('tests/data/UTF-8-test.txt'), ids=str)
def test_no_transformer(capfdbinary, stdin):
    with stdin, open('tests/data/UTF-8-test.txt', 'rb') as expected:
        assert STDINCommand(None).run() == 0
        out, err = capfdbinary.readouterr()
        assert out == expected.read()
        assert err == b''


def test_no_transformer_interrupted(capfd):
    with stdin_pipe():
        Timer(1.0, os.kill, [os.getpid(), signal.SIGINT]).start()
        assert STDINCommand(None).run() == 1
        out, err = capfd.readouterr()
        assert out == ''
        assert err == ''


@pytest.fixture
def replace_command():
    script = r"""
        from rainbow.command.stdin import STDINCommand
        from rainbow.transformer import ReplaceTransformer
        STDINCommand(ReplaceTransformer('liné', 'REPLACED')).run()
    """
    with subprocess.Popen(
        [sys.executable, '-c', dedent(script)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, bufsize=0
    ) as process:
        yield process


def assert_output(process, expected, timeout=10):
    ready = select.select([process.stdout], [], [], timeout)[0]
    assert (process.stdout.read(100) if ready else b'') == expected


def test_lines_are_not_delayed(replace_command):
    for _ in range(3):
        replace_command.stdin.write('a liné\n'.encode())
        assert_output(replace_command, b'a REPLACED\n')


def test_line_split_between_reads(replace_command):
    replace_command.stdin.write(b'first\nlin\xc3')
    assert_output(replace_command, b'first\n')
    assert_output(replace_command, b'', timeout=0.5)
    replace_command.stdin.write(b'\xa9\nlast')
    assert_output(replace_command, b'REPLACED\n')
    replace_command.stdin.close()
    assert replace_command.stdout.read() == b'last' + ansi.ANSI_RESET_ALL.encode()
