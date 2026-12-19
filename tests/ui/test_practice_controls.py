"""UI tests for the radio buttons and checkboxes on the Automation Practice page.

Covers US-201: TC-001, TC-002, TC-008, TC-009, TC-041
(see stories/US-201-test-cases.md).

Needs: pip install pytest-playwright && playwright install chromium
"""
import pytest
from playwright.sync_api import Page, expect

# The `practice_page` fixture lives in tests/ui/conftest.py.

pytestmark = pytest.mark.practice_site


# --- Locators -------------------------------------------------------------
# The <label for="radio1"> tags point at ids that do not exist, so the inputs
# have NO accessible name and get_by_label("Radio1") will not work. We scope by
# the fieldset's legend (role=group + name), which is accessible and stable.
# Individual inputs use their own value/id, which survive re-ordering.

def radio_group(page: Page):
    return page.get_by_role("group", name="Radio Button Example")


def radio(page: Page, number: int):
    return radio_group(page).locator(f'input[value="radio{number}"]')


def checkbox_group(page: Page):
    return page.get_by_role("group", name="Checkbox Example")


def checkbox(page: Page, number: int):
    return checkbox_group(page).locator(f"#checkBoxOption{number}")


# --- Radio buttons --------------------------------------------------------

def test_radios_none_selected_on_load(practice_page):
    """TC-001: 3 radios exist and none is selected."""
    radios = radio_group(practice_page).get_by_role("radio")
    expect(radios).to_have_count(3)
    # count of radios that are checked
    expect(radios.and_(practice_page.locator(":checked"))).to_have_count(0)


def test_radio_selecting_one_clears_the_others(practice_page):
    """TC-002: after Radio1 then Radio2, only Radio2 is selected."""
    # check() fails at once if the radio does not end up selected
    radio(practice_page, 1).check()
    radio(practice_page, 2).check()

    expect(radio(practice_page, 2)).to_be_checked()
    expect(radio(practice_page, 1)).not_to_be_checked()
    expect(radio(practice_page, 3)).not_to_be_checked()


# --- Checkboxes -----------------------------------------------------------

def test_checkboxes_all_unchecked_on_load(practice_page):
    """TC-008: 3 checkboxes exist and none is checked."""
    boxes = checkbox_group(practice_page).get_by_role("checkbox")
    expect(boxes).to_have_count(3)
    # count of checkboxes that are checked
    expect(boxes.and_(practice_page.locator(":checked"))).to_have_count(0)


def test_checkboxes_several_can_be_checked_together(practice_page):
    """TC-009: Option1 and Option3 checked, Option2 stays unchecked."""
    checkbox(practice_page, 1).check()
    checkbox(practice_page, 3).check()

    expect(checkbox(practice_page, 1)).to_be_checked()
    expect(checkbox(practice_page, 3)).to_be_checked()
    expect(checkbox(practice_page, 2)).not_to_be_checked()


# --- Alert ----------------------------------------------------------------

@pytest.mark.xfail(
    strict=True,
    reason="BUG-001: empty name shows 'Hello , share...' (bugs/BUG-001-empty-name-alert.md)",
)
def test_alert_with_empty_name_shows_no_greeting(practice_page):
    """TC-041: an empty name must not produce the "Hello ..." greeting alert.

    Only the part we know is wrong is asserted. TC-041 also expects a validation
    message, but the spec does not say where it appears (alert or inline), so it
    is NOT asserted yet; see the open question in bugs/BUG-001. Asserting a
    guessed location could keep this xfail from ever flipping once the bug is
    fixed, which would defeat strict=True.
    """
    dialogs = []

    def on_dialog(dialog):
        dialogs.append(dialog.message)
        dialog.accept()  # an open dialog freezes the page, so always close it

    # The handler must be registered BEFORE the click that opens the dialog.
    practice_page.on("dialog", on_dialog)

    name_box = practice_page.get_by_role("textbox", name="Enter Your Name")
    expect(name_box).to_have_value("")
    practice_page.get_by_role("button", name="Alert").click()

    greetings = [m for m in dialogs if m.startswith("Hello")]
    assert greetings == [], f"greeting alert shown for an empty name: {greetings}"
