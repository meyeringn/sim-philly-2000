# Accessibility Statement: SimPhilly 2000

I'm a Disabled civic technologist, and I build SimPhilly 2000 with Disabled people as the primary user, not an afterthought. This page says what has been tested, what I know still needs work, and how to tell me about a barrier.

**Live site:** https://meyeringn.github.io/sim-philly-2000/

## Target

SimPhilly 2000 aims to meet the **Web Content Accessibility Guidelines (WCAG) 2.2, Level AA**.

## How it's tested

- **Automated, on every change:** before a change goes live, axe-core checks each page against WCAG 2.2 A and AA rules at phone (375px) and desktop (1280px) widths. Any failure is flagged on the pull request. [See the latest results](https://github.com/meyeringn/sim-philly-2000/actions/workflows/accessibility.yml).
- **On every push and pull request:** `scripts/check.py` plays a full four-year game at desktop and phone widths and fails on console errors or basic accessibility problems (page language, one heading 1, heading order, image text, control names, duplicate ids). [See the check runs](https://github.com/meyeringn/sim-philly-2000/actions/workflows/check.yml).
- **Automated, every week:** the portfolio's weekly check scans this tool with axe-core against WCAG 2.1 A and AA rules. [See the latest results](https://github.com/meyeringn/meyeringn.github.io/actions/workflows/accessibility-check.yml).
- **By design:** every control is a real button, focus stays put when the screen redraws, the pixel city has a text description, high contrast is available, motion respects your device setting, and sound is off by default.
- **Manual review:** not yet completed. Planned: keyboard-only use, NVDA and VoiceOver screen readers, and 200% zoom on a phone-width screen.

Automated tools catch only some barriers. Until the manual review is done, please treat this tool as tested by machine, not yet by people.

## Known issues

| Issue | Who it affects | Workaround | Status |
| --- | --- | --- | --- |
| The pixel-art city is a picture. | Blind and low-vision players | Its text description updates as the city changes. | By design |

## Report a barrier

If something doesn't work for you, I want to know.

- [Open an issue](https://github.com/meyeringn/sim-philly-2000/issues/new?title=Accessibility%20barrier) (requires a free GitHub account), or
- Email meyeringn@gmail.com with "Accessibility" in the subject line.

Please describe what you were trying to do, what happened, and what device, browser, or assistive technology you use. I aim to reply within 5 business days.

**Last updated:** December 2026
