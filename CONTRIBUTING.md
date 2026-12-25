Contributing
============

Contributions are welcome, please take a look at the [issues list](https://github.com/nicoulaj/rainbow/issues).


Development environment
-----------------------

[mise](https://mise.jdx.dev) installs [uv](https://docs.astral.sh/uv), which installs Python and the dependencies:

```shell
mise install
mise run test                      # all tests
mise run test tests/test_cli.py    # some tests
mise run coverage                  # tests, with a coverage report in build/coverage
mise run lint                      # check code style
mise run format                    # fix code style
mise run benchmark                 # benchmarks
mise run build                     # packages, in dist
```

Set `UV_PYTHON` to use another Python version: `UV_PYTHON=pypy3.11 mise run test`.

Optionally, `uvx pre-commit install` checks the code style on each commit, and
`git config blame.ignoreRevsFile .git-blame-ignore-revs` hides formatting commits in `git blame`.


Adding a config
---------------

1. Add it to `rainbow/config/builtin`, and to the table of commands below.
2. Add an example of output to `tests/data/ref/<config>-001.log`.
3. Generate the expected result by running the tests once with `GENERATE_REFERENCES = True` in
   `tests/config/test_builtin.py`, and review it.


Commits and pull requests
-------------------------

[Release Drafter](https://github.com/release-drafter/release-drafter) writes the release notes from the titles of pull
requests and of commits pushed directly to `master`. Titles must follow
[Conventional Commits](https://www.conventionalcommits.org), with one commit or pull request per change:

| Title | Release notes section | Version |
|---|---|---|
| `feat!: ...`, `fix!: ...` | Breaking changes | major |
| `feat: ...`, `perf: ...` | Features | minor |
| `fix: ...` | Bug fixes | patch |
| `build(deps): ...` | Dependencies | patch |
| `docs: ...` | Documentation | patch |
| `build: ...`, `ci: ...` | Build and CI | patch |
| `refactor: ...`, `test: ...`, `style: ...`, `chore: ...` | Internal changes | patch |
| `chore(release): ...` | not listed | |

Pull requests without such a title are classified by label: `feature` or `improvement`, `bug`, `dependencies`.


Continuous integration
----------------------

- To change the supported Python versions, update `requires-python` and the classifiers in `pyproject.toml`, and the matrix
  in `.github/workflows/build.yml`.
- Pin actions to the commit of a release, followed by its exact version: `actions/checkout@<sha> # v7.0.1`. Dependabot
  updates both. The build fails if the version is missing or does not match.


Releasing
---------

Releases are published to PyPI by the `Release` GitHub Actions workflow, with
[trusted publishing](https://docs.pypi.org/trusted-publishers/): there is no token to manage. This requires:

- on [PyPI](https://pypi.org/manage/project/rainbow/settings/publishing/), a trusted publisher with owner `nicoulaj`,
  repository `rainbow`, workflow `release.yml` and environment `pypi`
- on GitHub, a `pypi` environment only accepting the `[0-9]*` tags, with a maintainer as required reviewer

To release version `X.Y.Z`:

1. Run `mise run release X.Y.Z`. It requires [`gh`](https://cli.github.com) and a Git signing key. In a temporary clone of
   `master`, it creates the release commit and tag, and the commit of the next development version. It asks for
   confirmation before pushing them.
2. Approve the deployment of the `Release` workflow, started by the tag. It tests, builds and publishes the packages, then
   updates the draft GitHub release. Do not push to `master` until step 3 is done, this would change the draft.
3. Review and publish the draft GitHub release.
4. Update the AUR package.


Commands wishlist
-----------------

This table contains an inventory of commands we could potentially support in rainbow, with their current status.
If you want to request and/or plan to working on one, please send a pull request to update this table.

| command / format     | rainbow support      | third party support                      | status                               |
| -------------------- | -------------------- | ---------------------------------------- | ------------------------------------ |
| acpi                 | :x:                  | cope                                     |                                      |
| ant                  | :x:                  | builtin color support, colorlogs         | :ok:                                 |
| apm                  | :x:                  | ccze                                     |                                      |
| arp                  | :x:                  | cope, cwrapper                           |                                      |
| arping               | :x:                  | cwrapper                                 |                                      |
| auth.log             | :x:                  | cwrapper                                 |                                      |
| blockdev             | :x:                  | cwrapper                                 |                                      |
| cal                  | :x:                  | cwrapper                                 |                                      |
| cc                   | :x:                  | cope                                     | rainbow config needed                |
| cksum                | :x:                  | cwrapper                                 | rainbow config needed                |
| clock                | :x:                  | cwrapper                                 |                                      |
| configure            | :x:                  | cwrapper, grc                            | rainbow config needed                |
| cpuinfo              | :x:                  | cwrapper                                 | rainbow config needed                |
| crontab              | :x:                  | cwrapper                                 |                                      |
| ctest                | :heavy_check_mark:   |                                          | :ok:                                 |
| cvs                  | :x:                  | colorcvs, grc                            |                                      |
| date                 | :x:                  | cwrapper                                 |                                      |
| df                   | :heavy_check_mark:   | dfc, cope, cwrapper, grc                 | :ok:                                 |
| diff                 | :heavy_check_mark:   | colordiff, grc, cwrapper                 | :ok:                                 |
| dig                  | :x:                  | cwrapper                                 | rainbow config needed                |
| distcc               | :x:                  | ccze                                     |                                      |
| dmesg                | :x:                  | cwrapper                                 |                                      |
| dpkg                 | :x:                  | ccze                                     |                                      |
| dprofpp              | :x:                  | cope                                     |                                      |
| du                   | :x:                  | cwrapper                                 |                                      |
| env                  | :heavy_check_mark:   | cwrapper                                 | :ok:                                 |
| esperanto            | :x:                  | grc                                      |                                      |
| example              | :x:                  | colorlogs                                |                                      |
| exim                 | :x:                  | ccze                                     |                                      |
| fdisk                | :x:                  | cope                                     |                                      |
| fetchmail            | :x:                  | ccze                                     |                                      |
| figlet               | :x:                  | cwrapper                                 |                                      |
| file                 | :x:                  | cwrapper                                 |                                      |
| find                 | :x:                  | cwrapper                                 | rainbow config needed                |
| finger               | :x:                  | cwrapper                                 |                                      |
| free                 | :x:                  | cwrapper, cope                           | rainbow config needed                |
| fstab                | :x:                  | cwrapper                                 |                                      |
| ftpstats             | :x:                  | ccze                                     |                                      |
| fuser                | :x:                  | cwrapper                                 |                                      |
| gcc                  | :x:                  | colorgcc, cope, cwrapper, grc            |                                      |
| g++                  | :x:                  | cwrapper, cope                           |                                      |
| git                  | :x:                  | partial builtin color support, colorlogs |                                      |
| group                | :x:                  | cwrapper                                 |                                      |
| groups               | :x:                  | cwrapper                                 |                                      |
| hdparm               | :x:                  | cwrapper                                 |                                      |
| hexdump              | :x:                  | cwrapper                                 |                                      |
| host                 | :heavy_check_mark:   | cwrapper                                 | :ok:                                 |
| hosts                | :x:                  | cwrapper                                 |                                      |
| httpd                | :x:                  | ccze                                     |                                      |
| icecast              | :x:                  | ccze                                     |                                      |
| id                   | :x:                  | cope, cwrapper                           | rainbow config needed                |
| ifconfig             | :heavy_check_mark:   | cwrapper, cope                           | :ok:                                 |
| inittab              | :x:                  | cwrapper                                 |                                      |
| iptables             | :x:                  | cwrapper                                 |                                      |
| irclog               | :x:                  | grc                                      |                                      |
| java stack traces    | :heavy_check_mark:   |                                          | :ok:                                 |
| last                 | :x:                  | cwrapper                                 |                                      |
| lastlog              | :x:                  | cwrapper                                 |                                      |
| ldap                 | :x:                  | grc                                      |                                      |
| log                  | :x:                  | grc                                      |                                      |
| lsattr               | :x:                  | cwrapper                                 |                                      |
| ls                   | :x:                  | dircolors, cope                          |                                      |
| lsmod                | :x:                  | cwrapper                                 |                                      |
| lsof                 | :x:                  | cwrapper                                 | rainbow config needed                |
| lspci                | :x:                  | cope                                     |                                      |
| lsusb                | :x:                  | cope                                     |                                      |
| ltrace-color         | :x:                  | cwrapper                                 |                                      |
| make                 | :x:                  | colormake, cwrapper, cope                | rainbow config needed                |
| md5sum               | :heavy_check_mark:   | cwrapper, cope                           | :ok:                                 |
| meminfo              | :x:                  | cwrapper                                 |                                      |
| messages             | :x:                  | cwrapper                                 |                                      |
| mount                | :x:                  | grc, cwrapper                            | rainbow config needed                |
| mpc                  | :x:                  | cope                                     |                                      |
| mpg123               | :x:                  | cwrapper                                 |                                      |
| mvn                  | :heavy_check_mark:   | colorslogs                               | :ok:                                 |
| netstat              | :x:                  | grc, cope, cwrapper                      | rainbow config needed                |
| nfsstat              | :x:                  | cwrapper                                 | rainbow config needed                |
| nmap                 | :x:                  | cwrapper, cope                           |                                      |
| nm                   | :x:                  | cope                                     |                                      |
| nocope               | :x:                  | cope                                     |                                      |
| nslookup             | :x:                  | cwrapper                                 |                                      |
| objdump              | :x:                  | cwrapper                                 |                                      |
| oops                 | :x:                  | ccze                                     |                                      |
| passwd               | :x:                  | cwrapper                                 |                                      |
| php                  | :x:                  | ccze                                     |                                      |
| ping                 | :heavy_check_mark:   | grc, cwrapper, cope                      | :ok:                                 |
| pmap                 | :x:                  | cwrapper, cope                           |                                      |
| pmap_dump            | :x:                  | cwrapper                                 |                                      |
| postfix              | :x:                  | ccze                                     |                                      |
| praliases            | :x:                  | cwrapper                                 |                                      |
| procmail             | :x:                  | ccze                                     |                                      |
| proftpd              | :x:                  | grc, ccze                                |                                      |
| ps                   | :x:                  | cwrapper, cope                           | rainbow config needed                |
| pstree               | :x:                  | cwrapper                                 | rainbow config needed                |
| quota                | :x:                  | cwrapper                                 |                                      |
| quotastats           | :x:                  | cwrapper                                 |                                      |
| readelf              | :x:                  | cope                                     |                                      |
| resolv               | :x:                  | cwrapper                                 |                                      |
| route                | :x:                  | cwrapper, cope                           |                                      |
| routel               | :x:                  | cwrapper                                 |                                      |
| screen               | :x:                  | cope                                     |                                      |
| sdiff                | :x:                  | cwrapper                                 |                                      |
| services             | :x:                  | cwrapper                                 |                                      |
| sha1sum              | :x:                  | cope                                     | rainbow config needed                |
| sha224sum            | :x:                  | cope                                     | rainbow config needed                |
| sha256sum            | :x:                  | cope                                     | rainbow config needed                |
| sha384sum            | :x:                  | cope                                     | rainbow config needed                |
| sha512sum            | :x:                  | cope                                     | rainbow config needed                |
| shasum               | :x:                  | cope                                     | rainbow config needed                |
| showmount            | :x:                  | cwrapper                                 |                                      |
| smbstatus            | :x:                  | cwrapper                                 |                                      |
| socklist             | :x:                  | cope                                     |                                      |
| squid                | :x:                  | ccze                                     |                                      |
| stat                 | :x:                  | cwrapper, cope                           |                                      |
| strace               | :x:                  | cope                                     | rainbow config needed                |
| sulog                | :x:                  | ccze                                     |                                      |
| super                | :x:                  | ccze                                     |                                      |
| svn                  | :x:                  | colorsvn                                 |                                      |
| sysctl               | :x:                  | cwrapper                                 |                                      |
| syslog               | :x:                  | cwrapper, ccze                           |                                      |
| tar                  | :x:                  | cwrapper                                 |                                      |
| tcpdump              | :heavy_check_mark:   | cwrapper, cope                           | :ok:                                 |
| tomcat               | :heavy_check_mark:   |                                          | :ok:                                 |
| tracepath            | :x:                  | cwrapper, cope                           |                                      |
| traceroute           | :heavy_check_mark:   | cope, grc, cwrapper                      | :ok:                                 |
| ulogd                | :x:                  | ccze                                     |                                      |
| umount               | :x:                  | cwrapper                                 |                                      |
| uname                | :x:                  | cwrapper                                 |                                      |
| uptime               | :x:                  | cwrapper                                 |                                      |
| users                | :x:                  | cwrapper                                 |                                      |
| vmstat               | :x:                  | cwrapper                                 |                                      |
| vsftpd               | :x:                  | ccze                                     |                                      |
| wc                   | :x:                  | cwrapper                                 |                                      |
| w                    | :x:                  | cwrapper, cope                           |                                      |
| wdiff                | :x:                  | grc                                      |                                      |
| wget                 | :x:                  | cope                                     |                                      |
| whereis              | :x:                  | cwrapper                                 |                                      |
| who                  | :x:                  | cwrapper, cope                           |                                      |
| xferlog              | :x:                  | cwrapper, ccze                           |                                      |
| xrandr               | :x:                  | cope                                     |                                      |
