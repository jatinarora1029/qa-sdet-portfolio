# US-201: Automation practice page controls

**As a** QA learner
**I want** a practice page where every common web control works correctly
**So that** I can test and automate each one reliably

**URL:** https://rahulshettyacademy.com/AutomationPractice/

## Acceptance criteria

### A. Radio buttons
1. There are three options, Radio1, Radio2 and Radio3, and none is selected when the page loads.
2. Only one can be selected at a time: selecting one clears the others.

### B. Suggestion box (autocomplete)
3. Typing part of a country name (for example "ind") shows a list of matching countries.
4. Selecting a suggestion fills the box with the full country name.
5. Typing text that matches no country shows no suggestions.

### C. Dropdown
6. The default value is "Select", and the options are Option1, Option2 and Option3.
7. The selected option stays shown in the dropdown.

### D. Checkboxes
8. There are three checkboxes (Option1-3), all unchecked when the page loads.
9. Any number can be checked at the same time, and clicking a checked box unchecks it.

### E. Switch window and tab
10. "Open Window" opens a new browser window. "Open Tab" opens a new tab.
11. The original page stays open and unchanged.

### F. Alerts
12. If you enter a name and click **Alert**, a browser alert appears with a message that includes that name.
13. **Confirm** shows a confirm dialog with OK and Cancel, and both close it.

### G. Web table (courses)
14. The table has the columns Instructor, Course and Price, with 10 rows.
15. All prices are numbers. One course is free (price 0).

### H. Show / hide element
16. **Hide** hides the text box and **Show** shows it again. The text you typed stays in it.

### I. Fixed-header table
17. The table has the columns Name, Position, City and Amount, with 9 rows.
18. The header stays fixed while the table body scrolls.
19. The page shows "Total Amount Collected: 296", which must equal the sum of the Amount column.

### J. Mouse hover
20. Hovering over "Mouse Hover" shows the options **Top** and **Reload**.
21. **Top** scrolls the page to the top. **Reload** reloads the page.

### K. iFrame
22. An embedded page loads inside the frame, and you can interact with its links.

### L. Footer links
23. All footer links open a page. The "Broken Link" link is expected to fail, and a test should detect it (status 400 or higher).

## Open questions (answered by an Explore run on 19 Dec 2026)
- **Alert with an empty name:** the alert shows "Hello , share this practice page and share your knowledge". There is no validation (possible bug).
- **Autocomplete:** suggestions start at 2 characters. Matching is case-insensitive and finds the text anywhere in the name. A leading space is not trimmed (possible bug).
- **Hidden field:** the box gets display: none, so automation tools refuse to type into it.
- **Total amount:** fixed text. The Amount cells cannot be edited in the UI.

## Notes
- Checked on the live page on 19 Dec 2026: section names, both tables and the 296 total.
- Checked on 19 Dec 2026: alert wording, when suggestions appear, keyboard selection, iframe link behaviour.
