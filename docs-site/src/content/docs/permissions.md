---
title: Permissions
description: Decide what the Autobahn assistant may do on its own and which actions need your approval.
---

You decide how much the assistant may do on its own. By default, it handles most steps in a chat without asking, and asks for your approval before sensitive ones, such as sending an email.

## Security levels

Every chat has a security level. To change it, open the plus menu in the chat and select **Security**.

| Level | Behavior |
|---|---|
| **Auto** (default) | Runs most steps without asking, and asks before it sends something |
| **Standard** | Asks until you allow a step for the chat |
| **Strict** | Asks before every step |

## Actions that need approval

Even at the default level, the assistant asks before it:

- opens a folder that you haven't shared with Autobahn
- writes or changes a file
- runs a command on your computer
- sends an email or changes something in a connected account
- buys, sends or deletes something in the browser

It can read your connected email and calendar without asking. If you don't approve a request, the action doesn't run.

In a task, you can select **Always allow in this chat** so that it doesn't ask for the same kind of step again. One approval in the browser can also cover the rest of a task.

Workflows are different: you approve their steps once, when you turn them on. For details, see [Workflows](../workflows/).

## Safe use

Autobahn recognizes risky actions by known commands and words, so it can miss one. Keep a backup of important folders before you use them in a task.

**Bypass permissions** in **Settings** > **Assistant** lets tasks work with far fewer requests. It is off by default. Leave it off if you want to approve changes to your files.

## Saved permissions

To see what you allowed permanently, go to **Settings** > **Tools** and open **Permissions**. When you remove a permission there, Autobahn asks again the next time.

## Activity

The chat shows each step the assistant took, so you can check what it did.
