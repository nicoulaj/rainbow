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

import subprocess

from rainbow import DEFAULT_PATH
from rainbow.command.print_aliases import PrintAliasesCommand


def test_empty_path(capsys):
    assert PrintAliasesCommand().run() == 0
    assert capsys.readouterr().out == ''


def test_only_installed_commands(capsys, tmp_path):
    for name in 'true', 'cat', 'does-not-exist':
        (tmp_path / f'{name}.cfg').touch()
    (tmp_path / 'directory').mkdir()
    assert PrintAliasesCommand([None, 'does-not-exist', str(tmp_path), str(tmp_path)]).run() == 0
    assert capsys.readouterr().out == "alias cat='rainbow cat'\nalias true='rainbow true'\n"


def test_eval(capsys):
    assert PrintAliasesCommand(DEFAULT_PATH).run() == 0
    aliases = capsys.readouterr().out
    result = subprocess.run(['bash', '-c', 'eval "$1"; alias env', 'bash', aliases], capture_output=True, text=True)
    assert result.stdout == "alias env='rainbow env'\n"
