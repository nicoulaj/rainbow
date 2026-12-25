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

from hatch_build import GENERATED_FILES, render
from rainbow.filter import FILTERS, FILTER_GROUPS

COMPLETIONS = ['completion.bash', 'completion.zsh']


@pytest.mark.parametrize("template", COMPLETIONS)
def test_completion_filter_included(template):
    completion = render(template)
    for filter in FILTERS:
        if filter.short_option:
            assert '-' + filter.short_option in completion
        assert '--' + filter.long_option in completion


def test_manpage_filter_group_included():
    man_page = render('rainbow.man')
    for filter_group in FILTER_GROUPS:
        assert filter_group.name in man_page
        assert filter_group.help in man_page


def test_manpage_filter_included():
    man_page = render('rainbow.man')
    for filter in FILTERS:
        if filter.short_option:
            assert '\\-' + filter.short_option in man_page
        assert '\\-\\-' + filter.long_option in man_page
        assert filter.help in man_page


@pytest.mark.parametrize("template", GENERATED_FILES)
def test_ends_with_new_line(template):
    assert render(template)[-1] == '\n'
