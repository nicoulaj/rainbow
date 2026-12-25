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


import pytest

from rainbow import is_enabled


@pytest.mark.parametrize('default', [True, False])
def test_is_enabled_unset(monkeypatch, default):
    monkeypatch.delenv('RAINBOW_ENABLE_STDOUT', raising=False)
    assert is_enabled('RAINBOW_ENABLE_STDOUT', default) == default


@pytest.mark.parametrize('value', ['1', 'true', 'True', 'yes', 'on'])
def test_is_enabled(monkeypatch, value):
    monkeypatch.setenv('RAINBOW_ENABLE_STDOUT', value)
    assert is_enabled('RAINBOW_ENABLE_STDOUT', False)


@pytest.mark.parametrize('value', ['', '0', 'false', 'False', 'no', 'off'])
def test_is_disabled(monkeypatch, value):
    monkeypatch.setenv('RAINBOW_ENABLE_STDOUT', value)
    assert not is_enabled('RAINBOW_ENABLE_STDOUT', True)
