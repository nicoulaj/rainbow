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
import sys

from hatchling.builders.hooks.plugin.interface import BuildHookInterface

ROOT = os.path.dirname(os.path.abspath(__file__))

# Paths in the installation prefix.
GENERATED_FILES = {
    'completion.bash': 'share/bash-completion/completions/rainbow',
    'completion.zsh': 'share/zsh/site-functions/_rainbow',
    'rainbow.man': 'share/man/man1/rainbow.1',
}


def render(template):
    from jinja2 import Environment, FileSystemLoader

    # Rainbow is not installed when building it.
    sys.path.insert(0, ROOT)
    try:
        from rainbow.filter import FILTERS, FILTER_GROUPS
    finally:
        sys.path.remove(ROOT)

    return (
        Environment(loader=FileSystemLoader(os.path.join(ROOT, 'templates')), keep_trailing_newline=True)
        .get_template(template)
        .render(filters=FILTERS, filter_groups=FILTER_GROUPS)
    )


class CustomBuildHook(BuildHookInterface):
    """Generate the man page and shell completions, and install them."""

    def initialize(self, version, build_data):
        for template, path in GENERATED_FILES.items():
            output = os.path.join(self.root, 'build', path)
            os.makedirs(os.path.dirname(output), exist_ok=True)
            with open(output, 'w', encoding='utf-8') as f:
                f.write(render(template))
            build_data['shared_data'][output] = path
