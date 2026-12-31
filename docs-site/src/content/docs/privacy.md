---
title: Privacy
description: Autobahn stores your chats on your computer. Learn when it uses the internet and how to limit that.
---

Autobahn stores your chats, your AI models and the assistant's memory on your computer. When you use a model on your computer, no AI provider sees your conversation.

## Internet use

Autobahn connects to the internet automatically to check for updates, load its lists of AI models and keep the Support chat available. It doesn't send usage statistics.

Some features also need the internet:

- **Web search** sends your search terms to a search service. It is on by default, and you can turn it off in **Settings** > **Tools**.
- **Connected accounts**, such as Gmail, exchange data with that service.
- **The browser** connects to the websites that the assistant opens. When you [allow a tab](#browser-extension), the assistant can use your sign-ins.
- **[Interactive pages](../interactive-pages/)** in a chat can connect to websites and send messages in your name in that chat.

## Online models

You can also use a model from an online provider. The provider then receives your chat, including the parts of files, emails and web pages that the assistant used in it. For private topics, use a model on your computer.

## Browser extension

Press the Autobahn button in a tab to allow the assistant in it. The tab stays allowed when you visit another site in it. While you allow a tab, the assistant can open more tabs in that browser and use your sign-ins.

The extension sends your browser name, its own version and a random profile ID to Autobahn on this computer. It sends the addresses and titles of allowed tabs and tabs the assistant opens. It updates them when they change.

When the assistant reads a page, the extension can send text, button labels and form values. It skips values in fields marked as passwords, one-time codes or payment card details. A screenshot captures the visible part of the active tab. It can include sensitive details.

Autobahn can include this content in a request to your chosen model. If the model runs on another computer or at an online provider, that computer or provider receives the content. Your chat can keep parts of the page.

The extension stores the profile ID on your computer. It keeps a list of allowed tabs for the browser session. Press the Autobahn button again to stop it in a tab. When you stop it in the last allowed tab, the assistant loses access to the other tabs it opened in that browser.

To disconnect the browser, disable or remove the extension. To delete a saved chat, use its menu.

We do not sell this data, and we use it only to do what you asked the assistant for. The use of information received from Google APIs follows the Chrome Web Store User Data Policy, including the Limited Use requirements.

## Earlier chats

When you ask about earlier chats, [Personal overview](../personal-organization/) can provide excerpts. Before you approve the request, check which computer will receive them.

## Support and reports

The Autobahn team receives the messages and files you send to [Support](../support/). **Include diagnostics** attaches system information and logs to your next message. A problem report includes technical details that you can review before you send it.

## Benchmarks

Opening **Share** to preview a [benchmark result](../benchmarks/) sends nothing. If you select **Send** or copy, save or share the picture, Autobahn tries to send the result to the team. You can save the picture even if delivery fails. **Received** confirms that the team got the result.
