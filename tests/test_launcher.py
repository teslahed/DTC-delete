"""Launcher tests — Linux-only (POSIX paths, 0o755 mode, / paths).

Same convention as the OBD reader project: do not run on Windows.
"""

from pathlib import Path

from launcher import (
    APP_NAME,
    LINUX_FILENAME,
    desktop_entry,
    offer_link,
    trust_desktop_file,
    write_linux_launcher,
)


def test_desktop_entry_points_at_the_given_project_folder(tmp_path: Path):
    project = tmp_path / "DTC-delete"
    entry = desktop_entry(project)
    assert f'Exec="{project}/InstallLinux.sh"' in entry
    assert f"Path={project}" in entry
    assert f"Icon={project}/assets/icon.png" in entry
    assert f"Name={APP_NAME}" in entry


def test_desktop_entry_escapes_characters_special_inside_quotes(tmp_path: Path):
    project = tmp_path / 'a"b$c'
    assert f'Exec="{tmp_path}/a\\"b\\$c/InstallLinux.sh"' in desktop_entry(project)


def test_linux_launcher_is_written_to_applications_folder(tmp_path: Path):
    project = tmp_path / "project"
    apps = tmp_path / "home" / ".local" / "share" / "applications"
    written = write_linux_launcher(project, apps)
    assert written == apps / LINUX_FILENAME
    assert written.read_text(encoding="utf-8") == desktop_entry(project)

    moved = tmp_path / "moved"
    write_linux_launcher(moved, apps)
    assert f"Path={moved}" in written.read_text(encoding="utf-8")


def test_trusted_desktop_file_is_executable(tmp_path: Path):
    launcher = write_linux_launcher(tmp_path / "project", tmp_path / "Desktop")
    trust_desktop_file(launcher)
    assert launcher.stat().st_mode & 0o777 == 0o755


def test_offer_link_creates_link_only_when_user_agrees(tmp_path: Path):
    project = tmp_path / "project"
    desktop = tmp_path / "Desktop"
    path = desktop / LINUX_FILENAME
    questions: list[str] = []

    def decline(question: str) -> bool:
        questions.append(question)
        return False

    result = offer_link(
        "a Desktop icon", path, desktop_entry(project),
        lambda: write_linux_launcher(project, desktop), decline,
    )
    assert result is None
    assert not path.exists()
    assert questions == [f"Create a Desktop icon for {APP_NAME}?"]

    result = offer_link(
        "a Desktop icon", path, desktop_entry(project),
        lambda: write_linux_launcher(project, desktop), lambda question: True,
    )
    assert result == path
    assert path.read_text(encoding="utf-8") == desktop_entry(project)


def test_offer_link_does_not_ask_when_link_is_up_to_date(tmp_path: Path):
    project = tmp_path / "project"
    desktop = tmp_path / "Desktop"
    path = write_linux_launcher(project, desktop)
    questions: list[str] = []

    result = offer_link(
        "a Desktop icon", path, desktop_entry(project),
        lambda: write_linux_launcher(project, desktop),
        lambda question: questions.append(question) or False,
    )
    assert result == path
    assert questions == []


def test_offer_link_force_ask_recreates_an_existing_link(tmp_path: Path):
    """Windows .lnk files cannot be content-compared, so a stale shortcut is
    refreshed only when the user agrees (force_ask=True)."""
    project = tmp_path / "project"
    desktop = tmp_path / "Desktop"
    path = write_linux_launcher(project, desktop)  # exists, up to date
    questions: list[str] = []

    result = offer_link(
        "a Desktop icon", path, desktop_entry(project),
        lambda: write_linux_launcher(project, desktop),
        lambda question: questions.append(question) or True,
        force_ask=True,
    )
    assert result == path
    assert questions == [f"Create a Desktop icon for {APP_NAME}?"]
    assert path.read_text(encoding="utf-8") == desktop_entry(project)