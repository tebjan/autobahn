"""Render the real app captures exported by the Autobahn showcase script."""

from html import escape
from pathlib import Path


ASSETS = Path(__file__).resolve().parents[1] / "docs" / "assets" / "showcase"


def figure(name, description, placement, *, eager=False):
    light = ASSETS / f"{name}-light.png"
    dark = ASSETS / f"{name}-dark.png"
    if not light.is_file() or not dark.is_file():
        return ""
    def asset_url(path):
        stat = path.stat()
        return f"/autobahn/assets/showcase/{path.name}?v={stat.st_size}-{stat.st_mtime_ns}"

    light_url, dark_url = asset_url(light), asset_url(dark)
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (
        f'<figure class="product-visual {escape(placement, quote=True)}">'
        f'<a href="{light_url}" class="product-visual-link" aria-label="{escape(description, quote=True)}">'
        f'<img data-theme-image data-light="{light_url}" data-dark="{dark_url}" '
        f'src="{light_url}" alt="{escape(description, quote=True)}" '
        f'width="1280" height="800" {loading}></a></figure>'
    )


def gallery():
    views = [
        ("devices", "Your computers", "Computers connected to Autobahn", "Share models and computing power across the computers in your home or office."),
        ("workflows", "Workflows", "Autobahn's workflow editor", "Recurring work can run automatically, from preparing a weekly project brief to collecting information for a report."),
        ("agent", "Personal agent", "Autobahn's personal agent interface", "Personal assistants have their own role, voice and memory for the work you do."),
        ("add-device", "Connect phone", "Autobahn's device connection options", "Chat with your AI on your phone using the models and computing power of your computer at home."),
        ("support", "Support chat", "Autobahn's support conversation", "Get help with Autobahn directly from the app."),
    ]
    controls, captions, panels = [], [], []
    for name, label, description, benefit in views:
        panel = figure(name, description, f"showcase-panel capture-{name}")
        if not panel:
            continue
        checked = " checked" if not controls else ""
        controls.append(f'<input type="radio" name="showcase-view" id="showcase-{name}"{checked}><label for="showcase-{name}">{escape(label)}</label>')
        captions.append(f'<p class="showcase-caption capture-{name}">{escape(benefit)}</p>')
        panels.append(panel)
    if not panels:
        return ""
    return '<div class="showcase-gallery"><div class="showcase-tabs" role="group" aria-label="Autobahn app views">' + "".join(controls) + '</div><div class="showcase-captions">' + "".join(captions) + '</div><div class="showcase-panels">' + "".join(panels) + '</div></div>'


def network():
    # Lucide icons (ISC), from the installed app icon library.
    monitor = '<rect width="20" height="14" x="2" y="3" rx="2"/><path d="M8 21h8M12 17v4"/>'
    server = '<rect width="20" height="8" x="2" y="2" rx="2"/><rect width="20" height="8" x="2" y="14" rx="2"/><path d="M6 6h.01M6 18h.01"/>'
    laptop = '<path d="M4 16V6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v10M3.946 15.987h16.108M4 16l-2 4h20l-2-4"/>'
    phone = '<rect width="14" height="20" x="5" y="2" rx="2"/><path d="M12 18h.01"/>'
    devices = [("Workstation", server), ("Office PC", monitor), ("Laptop", laptop), ("Phone", phone)]
    nodes = "".join(f'<div class="network-node"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{icon}</svg><span>{label}</span></div>' for label, icon in devices)
    return ('<figure class="network-visual" aria-label="Autobahn connects a workstation, office PC, laptop and phone">'
            '<div class="network-hub"><img src="/autobahn/assets/autobahn-logo.png" alt="" width="64" height="64"><span>Autobahn</span></div>'
            '<div class="network-stem" aria-hidden="true"></div><div class="network-nodes">' + nodes + '</div></figure>')
