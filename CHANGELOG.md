# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), versions follow
[SemVer](https://semver.org/) with release candidates such as `v0.1.0-rc.1`.

## [Unreleased]

### Changed

- The actions are registered when Home Assistant starts, not when the entry
  loads. Nothing changes in how you call them.
- Tests and CI: the types are checked with strict mypy.

## [v0.2.0] - 2026-12-06

### Added

- **Time windows for presence sources.** For somebody who only comes at set
  times, such as a cleaner with a Bluetooth tag. Tick **Use time windows**
  under **Sources (optional)** in the tracker's form, then set a start and an
  end per weekday on the tracker's device page. Outside a window the presence
  sources do not switch the tracker on; switching off, the switch, the buttons
  and the actions are never held back.
- **A device left behind at the end of a window.** When a window ends and
  nobody is home, the question about a device left behind comes **Away after**
  minutes later. A new window lifts a source lock and switches the tracker on
  straight away if a source is present.
- The diagnostics of each tracker list its windows, whether one is open now
  and when the next one starts or ends.

### Changed

- **Action needed: Home Assistant 2026.8 or newer is required.** The
  integration did not work on older versions, because it needs a device
  registry call that Home Assistant added in 2026.8; the minimum of 2026.6
  stated so far was wrong. Update Home Assistant before you update the integration.
- Tests and CI: the tests run every week against Home Assistant 2026.8 and the
  latest release.

Older versions are described in the
[GitHub releases](https://github.com/dabo53ck/virtual-presence-tracker-ha/releases).
