rainbow
=======

.. image:: https://img.shields.io/github/tag/nicoulaj/rainbow.svg
   :target: https://pypi.org/project/rainbow
   :alt: last release

.. image:: https://pepy.tech/badge/rainbow
   :target: https://pypi.org/project/rainbow
   :alt: downloads

.. image:: https://img.shields.io/pypi/pyversions/rainbow.svg
   :target: https://pypi.org/project/rainbow
   :alt: python versions

.. image:: https://github.com/nicoulaj/rainbow/actions/workflows/build.yml/badge.svg
   :target: https://github.com/nicoulaj/rainbow/actions
   :alt: continuous integration

.. image:: https://badges.gitter.im/nicoulaj/rainbow.svg
   :target: https://gitter.im/nicoulaj/rainbow
   :alt: gitter chat

----

**Easily colorize commands output using patterns.**
::

  rainbow [ --COLOR=PATTERN ... | --config CONFIG ] COMMAND

.. image:: https://raw.githubusercontent.com/nicoulaj/rainbow/master/.github/screenshot.svg
   :target: https://github.com/nicoulaj/rainbow
   :alt: screenshot


Examples
--------

Using the command line
~~~~~~~~~~~~~~~~~~~~~~
Prepend ``rainbow`` with ``--COLOR=PATTERN`` associations to your
command, for example:

-  Tail some log file with lines containing ``ERROR`` in red:
   ::

     rainbow --red=ERROR tail -f /var/log/my.log

-  You can also pipe commands output into rainbow:
   ::

     tail -f /var/log/my.log | rainbow --red=ERROR

-  Colors are disabled if the output is not a terminal, use ``--color`` to keep them:
   ::

     rainbow --color=always --red=ERROR cat /var/log/my.log | less -R


Using configs
~~~~~~~~~~~~~

Rainbow can load configuration for each command from files, which is the most convenient way to use it. When running ``rainbow mycommand``, rainbow will automatically look for a config named ``mycommand.cfg`` in ``~/.config/rainbow``, ``~/.rainbow``, ``/etc/rainbow``, or builtin configs:

-  Colorize the ``diff`` command output using the builtin config:
   ::

     rainbow diff file1 file2

-  Start my custom command, using ``~/.rainbow/mycommand.cfg``:
   ::

     rainbow mycommand

-  Always use rainbow for the installed commands that have a config, by adding this to ``~/.bashrc`` or ``~/.zshrc``:
   ::

     eval "$(rainbow --print-aliases)"

The syntax for writing configs is straightforward, see the
`builtin configs <https://github.com/nicoulaj/rainbow/blob/master/rainbow/config/builtin>`_
for examples. See also the `commands support table <https://github.com/nicoulaj/rainbow/blob/master/CONTRIBUTING.md>`_.


Writing patterns
~~~~~~~~~~~~~~~~

Patterns are `Python regular expressions <https://docs.python.org/3/library/re.html#regular-expression-syntax>`_:

-  Ignore the case with ``(?i)``: ``--red='(?i)error'``
-  Match whole words with ``\b``: ``--green='\binstalled'`` does not match ``reinstalled``
-  Color only a part of the match with ``(?<=...)`` and ``(?=...)``: ``--blue='\d\d-\d\d(?=T)'`` colors ``12-09`` in ``12-09T12:06``

In configs, a filter can have several patterns, one per line:
::

  [filters]
  bold:
    # Part 1
    first pattern
    second pattern

    # Part 2
    third pattern

Filters are applied one after the other, on a text that already contains the color codes of the previous ones. If
several filters match the same text, avoid ``^`` and ``\b`` next to it in the last ones.


Environment variables
~~~~~~~~~~~~~~~~~~~~~

-  ``RAINBOW_CONFIGS``: directory where configs are searched first.
-  ``RAINBOW_ENABLE_STDOUT`` and ``RAINBOW_ENABLE_STDERR``: set to ``1`` or ``0`` to force or disable colors. By default, they are enabled if the output is a terminal. The ``--color`` option takes precedence.


Installation
------------

Rainbow requires Python 3.11 or later, on Linux or macOS.

Using packages
~~~~~~~~~~~~~~

============================================  ============================================
 System                                        Installation instructions
============================================  ============================================
 Debian / RPM based                            `rainbow repository <https://software.opensuse.org/download.html?project=home%3Anicoulaj%3Arainbow&package=rainbow>`_ (`sources here <https://build.opensuse.org/package/show/home:nicoulaj:rainbow/rainbow>`_)
 Arch Linux                                    `AUR/rainbow <https://aur.archlinux.org/packages/rainbow>`_ / `AUR/rainbow-git <https://aur.archlinux.org/packages/rainbow-git>`_
 PyPI                                          ``uv tool install rainbow`` or ``pipx install rainbow``
============================================  ============================================


Building from sources
~~~~~~~~~~~~~~~~~~~~~

You can install the development version with `uv <https://docs.astral.sh/uv>`_:

::

    uv tool install git+https://github.com/nicoulaj/rainbow


Contributing
------------

Contributions are welcome, please see `CONTRIBUTING <https://github.com/nicoulaj/rainbow/blob/master/CONTRIBUTING.md>`_.


License
-------

This project is a fork of Linibou's colorex.
It is released under the terms of the `GNU General Public
License <https://www.gnu.org/licenses/gpl-3.0.html>`_. See ``COPYING`` for
details.
