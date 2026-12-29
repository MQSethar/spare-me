# Accessibility

Spare Me aims to make installation, instructions and comparisons usable with a keyboard, zoom and assistive technology. We welcome reports about the website, downloads and documentation.

## Ways to use Spare Me

- For a plain text version, open the [short prompt](https://mqsethar.github.io/spare-me/chatgpt.txt) or [full instructions](https://mqsethar.github.io/spare-me/prompts/system.txt). You can select and copy them without using the website controls.
- On the [setup page](https://mqsethar.github.io/spare-me/), use Tab and Shift+Tab to move between controls, and Enter or Space to select an installation method. If clipboard access fails, the page selects the text so you can copy it manually.
- The [comparison](https://mqsethar.github.io/spare-me/try.html) uses labeled choices. The four opening pairs are recorded replies. After a vote, choose Next question. Escape closes an open dialog. The written results remain on screen when you export a score image.
- For a noninteractive alternative, use the [setup guide](HOW-TO-USE.md) or [recorded results](evals/README.md).

## Test coverage and limits

The [browser checks](https://github.com/MQSethar/spare-me/actions/workflows/check.yml) exercise the homepage at 320, 390, 680, 768 and 1280 CSS pixels in Chrome. The guides run at the same widths. The comparison runs at 320, 390 and 1280 pixels. These checks cover layout and selected interactions. They are not a full accessibility audit.

The interactive comparison needs JavaScript. Wide tables may scroll sideways. A downloaded score image has no embedded text alternative. We have not completed a screen reader audit or tested every browser, magnification level or client. The project makes no formal conformance claim.

## Report a barrier

[Open a setup or accessibility issue](https://github.com/MQSethar/spare-me/issues/new?template=setup.md). Tell us the page or file, what you tried and what prevented you from continuing. If useful, include your browser, device, zoom level or assistive technology. A screenshot is optional. You do not need to share medical information or personal details.
