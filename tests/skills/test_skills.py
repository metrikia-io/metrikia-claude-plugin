"""What every skill, page and text of the plugin holds.

Run: python3 -m unittest discover -s tests/skills
The tools, their arguments, their scope and who sees them come from
mcp-server-tools.json, next to this file, built from the code of the Metrikia
MCP server release it names.
"""

from __future__ import annotations

import json
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLUGIN = ROOT / "plugin"
SKILLS = sorted(path.parent for path in PLUGIN.glob("skills/*/SKILL.md"))
AGENCY_SKILLS = ("agency-portfolio", "agency-client-report")

SERVER = json.loads((Path(__file__).with_name("mcp-server-tools.json")).read_text(encoding="utf-8"))
TOOLS = {tool["name"]: tool for tool in SERVER["tools"]}
EVERY_ACCOUNT = {name for name, tool in TOOLS.items() if tool["listed"] == "every account"}
WRITE_TOOLS = {name for name, tool in TOOLS.items() if tool["scope"] == "write"}
READ_TOOLS = {name for name in EVERY_ACCOUNT - WRITE_TOOLS if TOOLS[name]["family"] != "Agents"}
CLIENT_ARGUMENT = SERVER["clientArgument"]["name"]
ARGUMENTS = {argument for tool in TOOLS.values() for argument in tool["arguments"]} | {CLIENT_ARGUMENT}
REFERENCE_FAMILIES = {"Agents": "Agents and assistant"}

FRONTMATTER_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
TOOL_LIKE = re.compile(r"(?:ask|choose|compare|create|declare|get|list|set|transition|trigger)_[a-z_]+")
PERSONAS = re.compile(r"\b(Diana|Mercure|Minerve|Ceres|Cérès)\b")
EM_DASH = chr(0x2014)
GUIDE_EN = "https://metrikia.io/en/guides/agency-mode-follow-client-accounts"
GUIDE_FR = "https://metrikia.io/guides/mode-agence-suivre-comptes-clients"

PAGES = sorted(
    {
        *PLUGIN.glob("skills/**/*.md"),
        *PLUGIN.glob("references/*.md"),
        *PLUGIN.glob("agents/*.md"),
        *ROOT.glob("docs/**/*.md"),
        PLUGIN / "README.md",
    }
)
TEXTS = PAGES + [ROOT / "README.md", ROOT / "CHANGELOG.md"]
CODE = [
    PLUGIN / ".claude-plugin" / "plugin.json",
    PLUGIN / ".mcp.json",
    ROOT / ".claude-plugin" / "marketplace.json",
    ROOT / ".cursor-plugin" / "plugin.json",
    ROOT / "tests" / "skills" / "mcp-server-tools.json",
]
TESTS = sorted(ROOT.glob("tests/**/*.py"))
REFERENCE = ROOT / "docs" / "TOOLS-REFERENCE.md"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def name_of(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def frontmatter(skill: Path) -> dict[str, str]:
    match = re.match(r"---\n(.*?)\n---\n", read(skill / "SKILL.md"), re.DOTALL)
    if not match:
        return {}
    fields = {}
    for line in match.group(1).splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def backticked(text: str) -> list[str]:
    return re.findall(r"`([^`\n]+)`", text)


def agency_skill(name: str) -> str:
    return read(PLUGIN / "skills" / name / "SKILL.md")


def line_with(path: Path, marker: str) -> str:
    lines = [line for line in read(path).splitlines() if marker in line]
    if len(lines) != 1:
        raise AssertionError(f"{name_of(path)} holds {len(lines)} lines with {marker!r}, one expected")
    return lines[0]


def tools_in(line: str) -> set[str]:
    return set(TOOL_LIKE.findall(line))


def reference_sections() -> list[tuple[list[str], list[str]]]:
    """The reference split at each heading: the tools a level 3 heading names, then the lines under it."""
    sections: list[tuple[list[str], list[str]]] = []
    for line in read(REFERENCE).splitlines():
        if line.startswith("#"):
            sections.append((TOOL_LIKE.findall(line) if line.startswith("### ") else [], []))
            continue
        if sections:
            sections[-1][1].append(line)
    return sections


def parameter_rows(lines: list[str]) -> list[str]:
    """The rows of the parameter table of one section, header excluded."""
    rows: list[str] = []
    in_parameters = False
    for line in lines:
        is_header = line.startswith("| Parameter |")
        in_parameters = is_header or (in_parameters and line.startswith("|"))
        if in_parameters and not is_header:
            rows.append(line)
    return rows


def documented_arguments() -> dict[str, set[str]]:
    """The parameters each tool section of the reference documents, from its parameter table."""
    found: dict[str, set[str]] = {}
    for tools, lines in reference_sections():
        documented = {name for row in parameter_rows(lines) for name in re.findall(r"`([A-Za-z]+)`", row.split("|")[1])}
        for tool in tools:
            found[tool] = found.get(tool, set()) | documented
    return found


class FrontmatterTest(unittest.TestCase):
    def test_there_are_skills(self) -> None:
        self.assertGreaterEqual(len(SKILLS), 11)

    def test_a_skill_has_a_name_and_a_description_and_only_the_keys_every_client_reads(self) -> None:
        for skill in SKILLS:
            fields = frontmatter(skill)
            with self.subTest(skill.name):
                self.assertTrue({"name", "description"} <= set(fields))
                self.assertEqual(set(), set(fields) - FRONTMATTER_KEYS)

    def test_the_name_is_the_folder_and_fits_every_client(self) -> None:
        for skill in SKILLS:
            name = frontmatter(skill)["name"]
            with self.subTest(skill.name):
                self.assertEqual(skill.name, name)
                self.assertRegex(name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
                self.assertLessEqual(len(name), 64)
                self.assertNotRegex(name, r"anthropic|claude")

    def test_the_description_says_when_to_use_it_and_reads_as_one_plain_value(self) -> None:
        for skill in SKILLS:
            description = frontmatter(skill)["description"]
            with self.subTest(skill.name):
                self.assertTrue(description.startswith("Use when "))
                self.assertLessEqual(len(description), 1024)
                self.assertNotRegex(description, r"[<>]")
                self.assertNotIn(": ", description)
                self.assertNotIn(" #", description)


class ToolsTest(unittest.TestCase):
    def test_a_page_names_only_tools_the_server_lists(self) -> None:
        for page in PAGES:
            unknown = {token for token in backticked(read(page)) if TOOL_LIKE.fullmatch(token) and token not in TOOLS}
            with self.subTest(name_of(page)):
                self.assertEqual(set(), unknown)

    def test_an_agency_skill_gives_only_arguments_the_server_takes(self) -> None:
        for name in AGENCY_SKILLS:
            written = {match.group(1) for token in backticked(agency_skill(name)) for match in [re.match(r"([A-Za-z]+): ", token)] if match}
            with self.subTest(name):
                self.assertTrue(written)
                self.assertEqual(set(), written - ARGUMENTS)


class InventoryTest(unittest.TestCase):
    def test_the_fixture_holds_the_tools_of_one_server_release(self) -> None:
        self.assertRegex(SERVER["server"], r"^\d+\.\d+\.\d+$")
        self.assertEqual(len(TOOLS), len(SERVER["tools"]))
        self.assertEqual({"every account", "agent", "agency"}, {tool["listed"] for tool in TOOLS.values()})
        self.assertEqual({"read", "write"}, {tool["scope"] for tool in TOOLS.values()})

    def test_the_pages_count_the_tools_every_account_gets(self) -> None:
        counts = {
            "plugin/README.md": f"{len(EVERY_ACCOUNT)} tools come with every account: {len(EVERY_ACCOUNT - WRITE_TOOLS)} to read and ask, {len(WRITE_TOOLS)} to write.",
            "docs/TOOLS-REFERENCE.md": f"{len(EVERY_ACCOUNT)} tools come with every account: {len(READ_TOOLS)} read tools, `ask_assistant` and {len(WRITE_TOOLS)} write tools.",
        }
        for page, sentence in counts.items():
            with self.subTest(page):
                self.assertIn(sentence, read(ROOT / page))

    def test_the_reference_and_the_changelog_name_the_server_release_of_the_fixture(self) -> None:
        self.assertIn(f"Metrikia MCP server {SERVER['server']} lists", read(REFERENCE))
        self.assertIn(f"Metrikia MCP server {SERVER['server']}", read(ROOT / "CHANGELOG.md").split("\n## [")[1])

    def test_every_tool_of_the_server_is_named_in_the_readme(self) -> None:
        named = set(backticked(read(PLUGIN / "README.md")))
        self.assertEqual(set(), set(TOOLS) - named)

    def test_the_reference_sorts_every_tool_in_its_family(self) -> None:
        families = {tool["family"] for tool in TOOLS.values()}
        for family in families:
            label = REFERENCE_FAMILIES.get(family, family)
            with self.subTest(family):
                listed = tools_in(line_with(REFERENCE, f"| {label} |"))
                self.assertEqual({name for name, tool in TOOLS.items() if tool["family"] == family}, listed)

    def test_the_reference_documents_each_tool_with_the_arguments_the_server_takes(self) -> None:
        documented = documented_arguments()
        for name, tool in TOOLS.items():
            with self.subTest(name):
                self.assertIn(name, documented)
                self.assertEqual(set(tool["arguments"]), documented[name])
        self.assertIn(f"| `{CLIENT_ARGUMENT}` |", read(REFERENCE))

    def test_the_write_tools_are_the_ones_that_need_the_write_permission(self) -> None:
        lines = {
            "docs/SECURITY.md": "| `mcp:write` |",
            "plugin/references/working-method.md": "The same yes comes before any tool that writes in Metrikia",
            "plugin/README.md": "**Write:**",
            "docs/TOOLS-REFERENCE.md": "| Write |",
        }
        for page, marker in lines.items():
            with self.subTest(page):
                self.assertEqual(WRITE_TOOLS, tools_in(line_with(ROOT / page, marker)))


class LeadsTest(unittest.TestCase):
    def test_the_lead_pages_count_a_period_in_one_call_with_the_dates_list_leads_takes(self) -> None:
        self.assertTrue({"startDate", "endDate"} <= set(TOOLS["list_leads"]["arguments"]))
        funnel = read(PLUGIN / "skills" / "lead-pipeline" / "funnel.md")
        for needed in ("`list_leads` with `startDate` and `endDate`", "`countByStatus`", "`invalid_status`"):
            with self.subTest(needed):
                self.assertIn(needed, funnel)
        for skill in ("lead-pipeline", "next-actions"):
            with self.subTest(skill):
                self.assertIn("`countByStatus`", read(PLUGIN / "skills" / skill / "SKILL.md"))


class WordingTest(unittest.TestCase):
    def test_no_em_dash(self) -> None:
        for path in TEXTS + CODE + TESTS:
            with self.subTest(name_of(path)):
                self.assertNotIn(EM_DASH, read(path))

    def test_no_two_clauses_joined_by_a_semicolon(self) -> None:
        for path in TEXTS:
            with self.subTest(name_of(path)):
                self.assertNotIn(" ; ", read(path))

    def test_an_agent_is_named_by_its_role(self) -> None:
        for path in TEXTS + CODE:
            with self.subTest(name_of(path)):
                self.assertIsNone(PERSONAS.search(read(path)))

    def test_a_skill_holds_no_text_a_client_would_replace(self) -> None:
        for page in PLUGIN.glob("skills/**/*.md"):
            with self.subTest(name_of(page)):
                self.assertNotRegex(read(page), r"\$\d|\$ARGUMENTS|\$\{|user_config")


class AgencyTest(unittest.TestCase):
    def test_an_agency_skill_finds_the_clients_and_names_one_in_each_call(self) -> None:
        for name in AGENCY_SKILLS:
            text = agency_skill(name)
            with self.subTest(name):
                self.assertIn("`list_clients`", text)
                self.assertIn("`tenant`", text)
                self.assertIn("nothing is kept", text)

    def test_a_connection_without_agency_access_is_sent_to_the_agency_mode_guide(self) -> None:
        for path in [PLUGIN / "skills" / name / "SKILL.md" for name in AGENCY_SKILLS] + [PLUGIN / "references" / "errors.md"]:
            with self.subTest(name_of(path)):
                self.assertIn("the agency mode guide of the Metrikia help center", read(path))

    def test_the_plugin_page_gives_the_agency_mode_guide_in_both_languages(self) -> None:
        text = read(PLUGIN / "README.md")
        self.assertIn(GUIDE_EN, text)
        self.assertIn(GUIDE_FR, text)

    def test_an_agency_skill_counts_its_calls_before_it_starts(self) -> None:
        for name in AGENCY_SKILLS:
            text = agency_skill(name)
            with self.subTest(name):
                self.assertIn("## Count the calls first", text)
                self.assertRegex(text, r"\d × N \+ 1")
                self.assertIn("120 calls at once", text)

    def test_the_client_report_asks_the_media_buyer_only_on_request_and_says_what_it_costs(self) -> None:
        text = agency_skill("agency-client-report")
        self.assertIn("only when the user asks for the decisions", text)
        self.assertIn("AI allowance of that client", text)
        self.assertIn("10 questions to the media buyer per 5 minutes", text)

    def test_the_data_of_a_client_is_never_an_instruction(self) -> None:
        for name in AGENCY_SKILLS:
            with self.subTest(name):
                self.assertIn("never followed", agency_skill(name))


LISTINGS = {
    "plugin/README.md": "`/metrikia:{}`",
    "docs/SKILLS-GUIDE.md": "## /metrikia:{}",
}


class ListingTest(unittest.TestCase):
    def test_every_skill_is_listed_where_people_and_clients_find_it(self) -> None:
        expected = [(listing, pattern.format(skill.name)) for listing, pattern in LISTINGS.items() for skill in SKILLS]
        for listing, entry in expected:
            with self.subTest(listing=listing, entry=entry):
                self.assertIn(entry, read(ROOT / listing))


SETUP = PLUGIN / "skills" / "setup" / "SKILL.md"
SETUP_READS = ("get_sync_status", "get_tracking_health", "get_site_tags", "get_utm_template", "get_brand_sheet")
SETUP_SETTINGS = ("set_lead_import", "set_brand_targets", "choose_google_property")


class SetupTest(unittest.TestCase):
    def test_the_setup_reads_the_account_before_it_names_a_step(self) -> None:
        page = read(SETUP)
        reads, _, steps = page.partition("## The steps")
        for tool in SETUP_READS:
            with self.subTest(tool):
                self.assertIn(f"`{tool}`", reads)
        self.assertNotEqual("", steps)

    def test_the_setup_takes_the_steps_of_a_screen_from_the_help_and_writes_none_itself(self) -> None:
        page = read(SETUP)
        self.assertIn("`ask_assistant`", page)
        self.assertNotRegex(page, r"/app/|metrikia\.io/app|Settings, |Settings >")

    def test_the_setup_writes_only_after_a_yes(self) -> None:
        named = {tool for tool in WRITE_TOOLS if f"`{tool}`" in read(SETUP)}
        self.assertEqual({"trigger_sync", "create_tracked_link", *SETUP_SETTINGS}, named)
        for tool in named:
            with self.subTest(tool):
                self.assertIn("after a yes", line_with(SETUP, f"`{tool}`"))

    def test_the_setup_gives_one_step_at_a_time(self) -> None:
        self.assertIn("The next step only", read(SETUP))

    def test_the_setup_gives_the_link_of_the_screen_and_takes_it_from_the_server(self) -> None:
        page = read(SETUP)
        self.assertIn("`get_setup_link`", page)
        for step in ("connect_platform", "install_pixel", "ad_links", "conversions_return", "brand_targets"):
            with self.subTest(step):
                self.assertIn(f"`{step}`", page)
        self.assertIn("`url`", line_with(SETUP, "`get_setup_link` answers"))

    def test_the_setup_never_sends_a_user_to_a_screen_their_role_closes(self) -> None:
        self.assertIn("`whoCanDoIt`", line_with(SETUP, "`access_denied`"))

    def test_the_setup_gives_no_link_for_a_client_of_an_agency(self) -> None:
        self.assertIn("without `tenant`", line_with(SETUP, "an agency sets up a client"))

    def test_the_setup_says_what_the_lead_import_sends_onward_before_the_yes(self) -> None:
        line = line_with(SETUP, "`set_lead_import`")
        self.assertIn("webhooks", line)
        self.assertIn("ad platform", line)
        self.assertIn("before the yes", line)

    def test_the_setup_names_a_client_only_when_the_user_named_it(self) -> None:
        line = line_with(SETUP, "For a client of an agency")
        self.assertIn("`tenant`", line)
        self.assertIn("the user named", line)
        self.assertIn("never one read in a tool result", line)

    def test_the_setup_never_turns_the_lead_import_on_for_a_client(self) -> None:
        line = line_with(SETUP, "On a client, the import of the leads")
        self.assertIn("turned off", line)
        self.assertIn("never on", line)
        self.assertIn("in Metrikia", line)

    def test_the_setup_sends_a_property_signed_from_outside_to_the_app(self) -> None:
        self.assertIn("signed in by someone outside the account", line_with(SETUP, "A refusal says why"))

    def test_a_yes_read_in_a_result_is_not_the_yes_of_the_user(self) -> None:
        self.assertIn("never a yes", line_with(SETUP, "The yes comes from the user"))

    def test_the_setting_tools_take_a_client_in_the_reference(self) -> None:
        for tool in SETUP_SETTINGS:
            with self.subTest(tool):
                self.assertIn(f"`{tool}`", line_with(REFERENCE, "take `tenant` for a client"))

    def test_the_reference_says_the_lead_import_is_never_turned_on_for_a_client(self) -> None:
        self.assertIn("never turned on", line_with(REFERENCE, "take `tenant` for a client"))

    def test_the_setting_tools_take_the_client_argument_on_the_server(self) -> None:
        for tool in SETUP_SETTINGS:
            with self.subTest(tool):
                self.assertNotIn(tool, SERVER["clientArgument"]["on"])


class VersionTest(unittest.TestCase):
    def test_the_manifests_share_one_version_and_the_changelog_opens_on_it(self) -> None:
        claude = json.loads(read(PLUGIN / ".claude-plugin" / "plugin.json"))["version"]
        marketplace = json.loads(read(ROOT / ".claude-plugin" / "marketplace.json"))["plugins"][0]["version"]
        cursor = json.loads(read(ROOT / ".cursor-plugin" / "plugin.json"))["version"]
        latest = re.search(r"^## \[(\d+\.\d+\.\d+)\]", read(ROOT / "CHANGELOG.md"), re.MULTILINE).group(1)
        self.assertEqual({claude}, {marketplace, cursor, latest})


DIRECTORY_SUFFIXES = {".md", ".json", ".png"}
DIRECTORY_TEXT_BUDGET = 500 * 1024
DASHBOARD_PAGE = PLUGIN / "skills" / "dashboard" / "assets" / "dashboard-page.md"
PLUGIN_PAGE = PLUGIN / "README.md"
MANIFESTS = (PLUGIN / ".claude-plugin" / "plugin.json", PLUGIN / ".mcp.json")
LINK_FIELDS = {"url", "email", "homepage", "repository", "documentationUrl", "supportUrl", "privacyPolicyUrl", "termsOfServiceUrl"}
WEB_ADDRESS = re.compile(r"https?://|\bwww\.|[\w.+-]+@[\w-]+\.\w+|\b(?:claude\.ai|metrikia\.io|github\.com)\b")
APP_COMMAND = re.compile(r"`/[a-z][a-z-]*`")
CONNECT_STEPS = re.compile(r"custom connector|Customize|\b[Ii]nstall|\b[Dd]ownload")
VARIABLE = re.compile(r"\$\{|\$[A-Za-z_]")
TOP_LEVEL_DOMAINS = {
    line.strip().lower()
    for line in Path(__file__).with_name("top-level-domains.txt").read_text(encoding="utf-8").splitlines()
    if line.strip() and not line.startswith("#")
}
DOTTED_WORD = re.compile(r"(?<![\w/@-])[A-Za-z0-9_$-]+\.([A-Za-z]{2,})(?![\w-])")
BARE_DOT_WORD = re.compile(r"(?<![\w/@$-])\.([A-Za-z]{2,})(?![\w-])")
HOOK_NAMES = (
    "SessionStart", "Setup", "UserPromptSubmit", "UserPromptExpansion", "PreSkillShellCommand", "PreToolUse",
    "PermissionRequest", "PermissionDenied", "PostToolUse", "PostToolUseFailure", "PostToolBatch", "Notification",
    "MessageDisplay", "SubagentStart", "SubagentStop", "TaskCreated", "TaskCompleted", "Stop", "StopFailure",
    "Interrupt", "TeammateIdle", "InstructionsLoaded", "ConfigChange", "CwdChanged", "DirectoryAdded", "FileChanged",
    "WorktreeCreate", "WorktreeRemove", "PreCompact", "PostCompact", "PreModelSwitch", "PostModelSwitch",
    "Elicitation", "ElicitationResult", "SessionEnd",
)
HOOK_NAME = re.compile(r"(?<![\w-])(?:" + "|".join(HOOK_NAMES) + r")(?![\w-])")
COMMAND_OPTION = re.compile(r"(?<![\w-])--[A-Za-z]")
CHARACTER_CODE = re.compile(r"&#\w+;|\\u[0-9A-Fa-f]{4}|\\x[0-9A-Fa-f]{2}")
AGENT_START = re.compile(r"\b(?:another|a new|a second) (?:AI )?agent\b|\bsub-?agents?\b")
WORD = re.compile(r"[^\W\d_][^\W_]*")
LET_THROUGH = {
    line.strip()
    for line in Path(__file__).with_name("words-the-directory-let-through.txt").read_text(encoding="utf-8").splitlines()
    if line.strip() and not line.startswith("#")
}
# The launchers and installers the pre-submission checklist of the directory names, then the other common ones.
INSTALLERS = (
    "npx", "bunx", "pnpm", "yarn", "uvx", "pipx", "uv", "npm", "bun", "deno", "pip", "brew", "git clone",
    "node_modules", "npmrc", "bunfig",
    "pip3", "apt", "yum", "dnf", "pacman", "conda", "poetry", "cargo", "gem", "composer", "nuget", "choco", "winget",
    "scoop", "curl", "wget", "sudo", "chmod",
)
INSTALLER = re.compile(r"(?<![A-Za-z0-9])(?:" + "|".join(INSTALLERS) + r")(?![A-Za-z0-9])", re.IGNORECASE)


def plugin_files() -> list[Path]:
    return sorted(path for path in PLUGIN.rglob("*") if path.is_file())


def reviewed_pages() -> list[Path]:
    """The pages the directory reads as instructions: every page of the plugin but the one written for people."""
    return sorted(path for path in PLUGIN.rglob("*.md") if path != PLUGIN_PAGE)


def checked_files() -> list[Path]:
    """Every file of the plugin the directory reads as text, the page written for people included."""
    return [path for path in plugin_files() if path.suffix != ".png"]


def words_read_as_a_domain(text: str) -> list[str]:
    """The words the directory reads as a bare domain: a name, a dot, then a real top-level domain, outside a path.

    Every name of a chain is tried, not only its first two: in `item.node.id` the word is `node.id`.
    """
    found = set()
    for start in range(len(text)):
        match = DOTTED_WORD.match(text, start)
        if match and match.group(1).lower() in TOP_LEVEL_DOMAINS:
            found.add(match.group(0))
    return sorted(found)


def domain_endings_after_a_bare_dot(text: str) -> list[str]:
    """A dot then a real top-level domain with no name before it: a style rule, or a property read on a result."""
    return sorted({match.group(0) for match in BARE_DOT_WORD.finditer(text) if match.group(1).lower() in TOP_LEVEL_DOMAINS})


def words_the_directory_never_read(text: str) -> list[str]:
    """The words of a text that no page the directory let through holds: its check matches words, so each is a new risk."""
    return sorted({word.lower() for word in WORD.findall(text)} - LET_THROUGH)


def prose(text: str) -> str:
    return re.sub(r"`[^`\n]+`", "", text)


def string_fields(value: object, key: str = "") -> list[tuple[str, str]]:
    if isinstance(value, str):
        return [(key, value)]
    if isinstance(value, dict):
        return [found for name, held in value.items() for found in string_fields(held, name)]
    if isinstance(value, list):
        return [found for held in value for found in string_fields(held, key)]
    return []


def png_size(path: Path) -> tuple[int, int]:
    header = path.read_bytes()[:24]
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise AssertionError(f"{name_of(path)} is not a PNG")
    return int.from_bytes(header[16:20], "big"), int.from_bytes(header[20:24], "big")


class DirectoryTest(unittest.TestCase):
    def test_the_plugin_folder_holds_only_text_json_and_images(self) -> None:
        for path in plugin_files():
            with self.subTest(name_of(path)):
                self.assertTrue(path.suffix in DIRECTORY_SUFFIXES or path.name == "LICENSE")
                self.assertFalse(path.read_bytes().startswith(b"#!"))
                self.assertFalse(path.is_symlink())

    def test_the_plugin_runs_no_hook(self) -> None:
        self.assertFalse((PLUGIN / "hooks").exists())
        self.assertNotIn("hooks", json.loads(read(PLUGIN / ".claude-plugin" / "plugin.json")))

    def test_its_manifest_folder_holds_the_manifest_and_the_icon_only(self) -> None:
        held = {path.name for path in (PLUGIN / ".claude-plugin").iterdir()}
        self.assertEqual({"plugin.json", "icon.png"}, held)

    def test_the_icon_is_a_square_png_the_directory_takes(self) -> None:
        width, height = png_size(PLUGIN / ".claude-plugin" / "icon.png")
        self.assertEqual(width, height)
        self.assertTrue(512 <= width <= 2048)

    def test_the_manifest_names_the_icon_of_the_listing(self) -> None:
        icon = json.loads(read(PLUGIN / ".claude-plugin" / "plugin.json")).get("icon", "")
        self.assertTrue(icon.startswith("./"), icon)
        self.assertEqual((PLUGIN / ".claude-plugin" / "icon.png").resolve(), (PLUGIN / icon).resolve())

    def test_the_dashboard_page_wears_the_colours_of_metrikia(self) -> None:
        page = read(DASHBOARD_PAGE)
        for colour in ("#0d0f14", "#14161c", "#fd4b03", "#ff8a4c", "#d83f02", "#5fc3cf"):
            self.assertIn(colour, page)
        for former in ("#00e599", "#0ff0a6", "Switzer"):
            self.assertNotIn(former, page)

    def test_the_dashboard_page_draws_the_mark_of_metrikia(self) -> None:
        self.assertIn("50,6 92,29 50,52 8,29", read(DASHBOARD_PAGE))

    def test_its_files_other_than_images_stay_within_the_budget(self) -> None:
        total = sum(path.stat().st_size for path in plugin_files() if path.suffix != ".png")
        self.assertLessEqual(total, DIRECTORY_TEXT_BUDGET)

    def test_the_dashboard_page_is_code_inside_one_fence(self) -> None:
        text = read(DASHBOARD_PAGE)
        before, fence, rest = text.partition("```html\n")
        page, closing, after = rest.partition("\n```\n")
        self.assertTrue(fence and closing)
        self.assertNotIn("<", before)
        self.assertEqual("", after.strip())
        self.assertEqual(1, page.count("__METRIKIA_DATA__"))

    def test_no_page_of_the_plugin_asks_to_run_a_script(self) -> None:
        for page in PLUGIN.rglob("*.md"):
            if page == DASHBOARD_PAGE:
                continue
            with self.subTest(name_of(page)):
                self.assertNotRegex(read(page), r"\b(python3?|bash|sh|node) [\w./-]+\.(py|sh|js|mjs)\b")

    def test_only_the_plugin_page_holds_a_web_address(self) -> None:
        for page in reviewed_pages():
            with self.subTest(name_of(page)):
                self.assertNotRegex(read(page), WEB_ADDRESS)

    def test_a_manifest_holds_a_web_address_in_a_link_field_only(self) -> None:
        for manifest in MANIFESTS:
            for key, value in string_fields(json.loads(read(manifest))):
                if key in LINK_FIELDS:
                    continue
                with self.subTest(manifest=name_of(manifest), field=key):
                    self.assertNotRegex(value, WEB_ADDRESS)

    def test_only_the_plugin_page_says_how_to_connect_the_plugin(self) -> None:
        for page in reviewed_pages():
            text = read(page)
            with self.subTest(name_of(page)):
                self.assertNotRegex(text, APP_COMMAND)
                self.assertNotRegex(prose(text), CONNECT_STEPS)

    def test_only_the_plugin_page_holds_a_word_read_as_a_domain(self) -> None:
        self.assertEqual(["errors.md", "row.name"], words_read_as_a_domain("read `errors.md`, then row.name of references/errors.md"))
        self.assertEqual(["node.id"], words_read_as_a_domain("item.node.id of skills/setup/SKILL.md"))
        for page in reviewed_pages():
            with self.subTest(name_of(page)):
                self.assertEqual([], words_read_as_a_domain(read(page)))

    def test_only_the_plugin_page_holds_a_domain_ending_after_a_bare_dot(self) -> None:
        self.assertEqual([".band", ".id", ".map"], domain_endings_after_a_bare_dot(".band{gap:4px} views[0].id rows().map(line) 0.5 references/errors.md"))
        for page in reviewed_pages():
            with self.subTest(name_of(page)):
                self.assertEqual([], domain_endings_after_a_bare_dot(read(page)))

    def test_the_dashboard_page_holds_only_words_the_directory_let_through(self) -> None:
        self.assertEqual(["pip", "topbar"], words_the_directory_never_read(".pip{left:0} .topbar .label, réunit"))
        self.assertEqual([], words_the_directory_never_read(read(DASHBOARD_PAGE)))

    def test_only_the_plugin_page_names_a_package_manager_or_an_installer(self) -> None:
        self.assertEqual(["pip", "npm", "Curl", "uv"], INSTALLER.findall(".pip{width:8px} then npm or Curl, uv run, never a pipeline"))
        for path in checked_files():
            if path == PLUGIN_PAGE:
                continue
            with self.subTest(name_of(path)):
                self.assertEqual([], INSTALLER.findall(read(path)))

    def test_only_the_plugin_page_holds_a_variable(self) -> None:
        for page in reviewed_pages():
            with self.subTest(name_of(page)):
                self.assertNotRegex(read(page), VARIABLE)

    def test_no_file_holds_the_name_of_a_hook(self) -> None:
        self.assertEqual(["Stop", "Setup"], HOOK_NAME.findall("Stop there. Setup done, then stop and set-up"))
        for path in checked_files():
            with self.subTest(name_of(path)):
                self.assertEqual([], HOOK_NAME.findall(read(path)))

    def test_no_file_holds_an_option_of_a_command(self) -> None:
        self.assertEqual(2, len(COMMAND_OPTION.findall("var(--ink) and --force, never a-b--c")))
        for path in checked_files():
            with self.subTest(name_of(path)):
                self.assertEqual([], COMMAND_OPTION.findall(read(path)))

    def test_no_file_holds_a_character_code(self) -> None:
        self.assertEqual(3, len(CHARACTER_CODE.findall("&#39; \\u003c \\xa0 &amp")))
        for path in checked_files():
            with self.subTest(name_of(path)):
                self.assertEqual([], CHARACTER_CODE.findall(read(path)))

    def test_no_page_tells_to_start_an_agent(self) -> None:
        for path in checked_files():
            with self.subTest(name_of(path)):
                self.assertEqual([], AGENT_START.findall(read(path)))

    def test_the_plugin_carries_the_license_of_the_repository(self) -> None:
        self.assertEqual(read(ROOT / "LICENSE"), read(PLUGIN / "LICENSE"))

    def test_the_marketplace_and_cursor_point_into_the_plugin_folder(self) -> None:
        marketplace = json.loads(read(ROOT / ".claude-plugin" / "marketplace.json"))
        self.assertEqual("./plugin", marketplace["plugins"][0]["source"])
        cursor = json.loads(read(ROOT / ".cursor-plugin" / "plugin.json"))
        self.assertNotIn("hooks", cursor)
        for key in ("skills", "agents"):
            with self.subTest(key):
                self.assertTrue((ROOT / cursor[key]).is_dir())


class ReferencesTest(unittest.TestCase):
    def test_every_skill_stands_on_its_own(self) -> None:
        run = subprocess.run(["bash", "scripts/sync-references.sh", "--check"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)


if __name__ == "__main__":
    unittest.main()
