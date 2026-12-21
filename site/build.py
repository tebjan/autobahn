"""Build the public, static Autobahn website from its reviewed editorial data."""

import json
import re
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path
import evidence
import product_content
import showcase


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs"
BASE = "https://tebjan.github.io/autobahn/"
SOCIAL_CARD = OUT / "assets" / "social-card.jpg"
SOCIAL_IMAGE = f"{BASE}assets/social-card.jpg?v={SOCIAL_CARD.stat().st_size}-{SOCIAL_CARD.stat().st_mtime_ns}"
DISCORD = "https://discord.gg/A2TcnRJXmQ"
GITHUB = "https://github.com/tebjan/autobahn"
X_HANDLE = "@autolocal_ai"
X_PROFILE = f"https://x.com/{X_HANDLE.removeprefix('@')}"
SOCIAL_ICONS = {
    name: ET.parse(OUT / "assets" / f"{name}.svg").getroot().find("{http://www.w3.org/2000/svg}path").get("d")
    for name in ("github", "discord", "x")
}
PRODUCT_HEADLINE = re.search(r'<h3 align="center">([^<]+)</h3>', (ROOT / "README.md").read_text(encoding="utf-8")).group(1)
PAGES = []


def link(path, label, cls="", *, icon_only=False):
    href = path if path.startswith("https://") else BASE + path
    icon = "github" if href == GITHUB or href.startswith(GITHUB + "/") else "discord" if href == DISCORD else "x" if href == X_PROFILE else ""
    content = escape(label)
    attributes = ""
    if icon:
        cls = f"{cls} social-link".strip()
        markup = f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="{escape(SOCIAL_ICONS[icon], quote=True)}"/></svg>'
        if icon_only:
            cls += " social-icon-link"
            attributes = f' aria-label="Autobahn on {escape(label, quote=True)}" title="{escape(label, quote=True)}"'
            content = markup
        else:
            content = f'{markup}<span>{content}</span>'
    style = f' class="{cls}"' if cls else ""
    return f'<a href="{escape(href, quote=True)}"{style}{attributes}>{content}</a>'


def local_link(path, label, cls=""):
    # Absolute project-path URLs work on the GitHub project site and its local preview.
    style = f' class="{cls}"' if cls else ""
    return f'<a href="/autobahn/{escape(path, quote=True)}"{style}>{escape(label)}</a>'


def button(path, label, secondary=False):
    cls = "button secondary" if secondary else "button"
    return link(path, label, cls) if path.startswith("https://") else local_link(path, label, cls)


def intro(title, description):
    lead = f'<p class="lead">{escape(description)}</p>' if description else ""
    return f'<header class="page-intro"><h1>{escape(title)}</h1>{lead}</header>'


def page(path, title, description, body, *, home=False, article=False, schema=None, breadcrumbs=None):
    canonical = BASE + path
    assets = "/autobahn/assets/"
    navigation = [("features/", "Features"), ("hardware/", "Hardware"), ("models/", "Models"), ("benchmarks/", "Benchmarks"), ("guides/", "Guides"), ("compare/", "Compare"), ("blog/", "Blog")]
    primary_navigation = [("features/", "Features"), ("benchmarks/", "Performance"), ("guides/", "Guides"), ("blog/", "Blog")]
    performance_navigation = [("benchmarks/", "Benchmarks"), ("hardware/", "Hardware"), ("models/", "Models"), ("compare/", "Compare")]
    performance_page = any(path.startswith(href) for href, _ in performance_navigation)
    nav_links = []
    for href, label in primary_navigation:
        current = ' aria-current="page"' if path.startswith(href) or (href == "benchmarks/" and performance_page) else ""
        nav_links.append(f'<a href="/autobahn/{href}"{current}>{label}</a>')
    nav = "".join(nav_links) + link(GITHUB, "GitHub")
    section_nav = ""
    if performance_page:
        links = []
        for href, label in performance_navigation:
            current = ' aria-current="page"' if path.startswith(href) else ""
            links.append(f'<a href="/autobahn/{href}"{current}>{label}</a>')
        section_nav = '<nav class="section-nav" aria-label="Performance topics">' + "".join(links) + '</nav>'
    structured = {"@type": "WebSite" if home else ("TechArticle" if article and path.startswith("benchmarks/") else "Article" if article else "CollectionPage" if path in dict(navigation) else "WebPage"), "name": title, "url": canonical, "description": description, "inLanguage": "en", "publisher": {"@id": BASE + "#organization"}}
    if article:
        structured["author"] = {"@id": BASE + "#organization"}
        structured["headline"] = title
    organization = {"@type": "Organization", "@id": BASE + "#organization", "name": "Autobahn", "url": BASE, "logo": BASE + "assets/autobahn-logo.png", "sameAs": [GITHUB, X_PROFILE]}
    graph = [organization, structured, *(schema or [])]
    crumb_html = ""
    if path:
        parent = path.split("/")[0] + "/"
        parents = breadcrumbs if breadcrumbs is not None else ([(parent, dict(navigation)[parent])] if parent in dict(navigation) and parent != path else [])
        crumbs = [("", "Home"), *parents, (path, title.split(" | Autobahn")[0].split(": local AI benchmarks")[0])]
        graph.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": name, "item": BASE + route} for i, (route, name) in enumerate(crumbs, 1)]})
        crumb_html = '<nav class="breadcrumbs" aria-label="Breadcrumb">' + '<span aria-hidden="true">/</span>'.join(local_link(route, name) for route, name in crumbs[:-1]) + '</nav>'
    structured_data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("<", "\\u003c")
    html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#f2f1ee" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#131b1e" media="(prefers-color-scheme: dark)">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description, quote=True)}">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="{'website' if home else 'article'}">
  <meta property="og:site_name" content="Autobahn">
  <meta property="og:locale" content="en_US">
  <meta property="og:title" content="{escape(title, quote=True)}">
  <meta property="og:description" content="{escape(description, quote=True)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{SOCIAL_IMAGE}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Autobahn. Local AI: Your machine. Your models. No limits. Two people working in a shared office.">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="{X_HANDLE}">
  <meta name="twitter:title" content="{escape(title, quote=True)}">
  <meta name="twitter:description" content="{escape(description, quote=True)}">
  <meta name="twitter:image" content="{SOCIAL_IMAGE}">
  <meta name="twitter:image:alt" content="Autobahn. Local AI: Your machine. Your models. No limits. Two people working in a shared office.">
  <meta name="robots" content="index,follow,max-image-preview:large">
  <link rel="icon" href="{assets}favicon-32.png" sizes="32x32" type="image/png">
  <link rel="icon" href="{assets}favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{assets}apple-touch-icon.png" sizes="180x180">
  <link rel="manifest" href="{assets}site.webmanifest">
  <script src="{assets}theme.js"></script>
  <link rel="stylesheet" href="{assets}site.css">
  <script type="application/ld+json">{structured_data}</script>
  <script defer src="{assets}evidence.js"></script>
  <script defer src="{assets}site-navigation.js"></script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header"><div class="header-inner">
    <a class="brand" href="/autobahn/" aria-label="Autobahn home"><img data-theme-logo data-light="{assets}autobahn-wordmark.svg" data-dark="{assets}autobahn-wordmark-dark.svg" src="{assets}autobahn-wordmark.svg" alt="Autobahn" width="732" height="88"></a>
    <nav aria-label="Main navigation">{nav}</nav>
    <div class="header-actions">
      {button('get/', 'Get Autobahn')}
      <div data-kit-theme-select></div>
    </div>
  </div></header>
  <main id="main"><div id="page-navigation">{crumb_html}{section_nav}</div><div id="page-content">{body}</div></main>
  <footer class="site-footer"><div class="footer-inner">
    <a class="brand" href="/autobahn/" aria-label="Autobahn home"><img data-theme-logo data-light="{assets}autobahn-wordmark.svg" data-dark="{assets}autobahn-wordmark-dark.svg" src="{assets}autobahn-wordmark.svg" alt="Autobahn" width="732" height="88"></a>
    <div class="footer-links"><nav aria-label="Footer navigation">{local_link('features/', 'Features')}{local_link('benchmarks/', 'Performance')}{local_link('guides/', 'Guides')}{local_link('blog/', 'Blog')}<a href="/autobahn/sitemap.xml">Sitemap</a></nav><div class="footer-socials" aria-label="Autobahn social profiles" role="group">{link(GITHUB, 'GitHub', icon_only=True)}{link(DISCORD, 'Discord', icon_only=True)}{link(X_PROFILE, 'X', icon_only=True)}</div></div>
  </div></footer>
</body>
</html>
'''
    folder = OUT / path
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.html").write_text(html, encoding="utf-8")
    PAGES.append(canonical)


def home():
    hero_photo = '<figure class="hero-image"><img src="assets/shared-work.webp" alt="Two people working in a bright, quiet studio" width="1500" height="1000" fetchpriority="high"></figure>'
    work_photo = '<figure class="work-image"><img src="assets/everyday-work.webp" alt="A person working at a computer in a sunlit home studio" width="1500" height="844" loading="lazy"></figure>'
    demo = showcase.gallery()
    product_section = f'''<section class="product-band"><div class="section product-stage"><div class="stage-intro"><h2>Your machine. Your models. No limits.</h2></div>{demo}</div></section>''' if demo else ""
    body = f'''
<section class="hero"><div class="hero-content">
  <h1>{escape(PRODUCT_HEADLINE)}</h1>
  <p class="hero-description">Get things done on your machine, powered by the fastest AI inference engine on Windows, macOS and Linux.</p>
  <p>Autobahn finds the AI models that deliver the best answers and speed on your computer. It sets everything up, keeps it up to date and continuously improves its performance.</p>
  {button('get/', 'Get Autobahn')}
  </div>{hero_photo}</section>
<section class="everyday-band"><div class="section everyday">{work_photo}<div class="everyday-content"><h2>Your personal AI assistant.</h2><p>Autobahn helps organize your work and everyday life, turn scattered information into clear plans, prepare for meetings and get things done.</p><div class="story-links">{local_link('features/personal-assistant/', 'Personal assistance and organization')}{local_link('features/getting-work-done/', 'Email, calendars and documents')}{local_link('features/recurring-work/', 'Recurring work')}{local_link('features/research/', 'Research and understanding')}{local_link('features/create/', 'Create and build')}{local_link('features/across-devices/', 'AI across devices')}{local_link('features/private-ai/', 'Private, powerful AI')}</div></div></div></section>
<section class="section network-section"><div class="network-copy"><h2>Your AI across devices.</h2><p>Chat with your AI on your phone, powered by your computer at home. Share AI models and computing power across your computers at home and in the office.</p>{local_link('blog/phone-ai/', 'Your AI on your phone', 'text-link')}</div>{showcase.network()}</section>
{product_section}
<section class="value-band"><div class="section value-content"><h2>Your AI keeps getting better.</h2><div><p>Our dedicated benchmarks and voluntary community contributions help Autobahn recommend models that give better answers and run faster on your computer. Autobahn manages memory and makes new model and engine improvements available through easy in-app updates.</p><div class="value-links">{local_link('blog/continuous-improvement/', 'How updates work', 'text-link')}{local_link('benchmarks/', 'Performance benchmarks', 'text-link')}</div></div></div></section>
<section class="section home-privacy"><h2>Work privately on your computer.</h2><p>Your AI can process your personal notes and documents directly on your computer.</p><p>{local_link('guides/privacy/', 'Local AI and privacy', 'text-link')}</p></section>'''
    software = {"@type": "SoftwareApplication", "name": "Autobahn", "applicationCategory": "ProductivityApplication", "operatingSystem": "Windows, macOS, Linux", "description": "A local AI workstation that automatically selects, sets up, updates and improves AI for the person's computer.", "url": BASE, "publisher": {"@id": BASE + "#organization"}}
    page("", "Autobahn | Local AI workstation for Windows, macOS and Linux", "Your personal AI assistant for organizing everyday life and getting things done. Autobahn improves your local AI.", body, home=True, schema=[software])




GUIDES = [
    ("personal-assistant", "Your personal AI assistant", "Organize everyday work, plan what matters and get help working through information and decisions.", "A personal AI assistant can turn scattered notes into a clear plan, help prioritize competing tasks, make complex information easier to understand and help you move work forward. Autobahn prepares and continuously improves the AI on your computer, so you can focus on organizing and doing the work itself.", "guides/documents/", "Documents and research"),
    ("what-can-local-ai-do", "What can local AI do?", "Local AI helps you organize your work, understand information, learn, create and code, directly on your computer.", "A model can help turn rough ideas into a plan, summarize a text, explain a complicated topic or suggest a way to solve a problem. Autobahn finds models suited to your work and hardware, and keeps improving the experience as better models become available.", "guides/personal-assistant/", "Personal AI assistant"),
    ("documents", "Local AI for documents and research", "Make sense of long documents, compare information and find the important details in material you work with.", "Local AI can summarize a report, explain a dense passage, organize related ideas and help develop better questions. Keeping sensitive working material on your own computer can be especially valuable for professional and personal documents. Autobahn manages the memory for the work, including the amount of text a model can handle.", "guides/context/", "Working with long documents"),
    ("learning", "Local AI for learning and problem-solving", "Explore a new subject, ask follow-up questions and get explanations at your own pace.", "AI can give examples, explain a topic in simpler language, help work through a problem and turn material into questions for practice. Different models have different strengths. Autobahn evaluates answer quality and response speed so the model suited to a person's computer gets more useful over time.", "guides/quality/", "Answer quality"),
    ("coding", "Local AI for coding and technical work", "Get help understanding code, exploring solutions, debugging and working through technical problems on your machine.", "Long projects benefit from enough working memory to keep relevant code and instructions in view. Responsive generation matters when the work involves frequent questions and edits. Autobahn continuously improves how models perform on available hardware; the benchmark library measures code editing, response speed and parallel work.", "benchmarks/", "Code and performance benchmarks"),
    ("writing", "Local AI for writing and creativity", "Turn notes and ideas into clear writing, explore different approaches and refine your work on your own computer.", "AI can help develop an outline, make a difficult passage easier to understand, translate a draft or explore alternative wording. It can also help with the repetitive parts of writing, leaving more time for original thinking. Autobahn handles model selection and performance so the experience fits the machine you already use.", "guides/privacy/", "Local AI and privacy"),
    ("privacy", "Is local AI private?", "Local AI can process requests and documents on your computer.", "Personal notes, drafts and confidential working material can stay on the machine when processing happens locally. Model files are downloaded to the computer and local inference can run without a per-request cloud service. Connected online services use their own connections and data policies. Autobahn handles local model downloads, setup and performance.", "get/", "Get Autobahn"),
    ("cost", "What does local AI cost?", "Local AI uses the computer you already own. Local requests have no per-token service fee.", "The costs of running a model on your machine include electricity, storage and the hardware itself. A more capable computer can support larger models and more simultaneous work. Autobahn reuses existing models, manages downloads and optimizes the AI to make the most of the available memory and processing power.", "hardware/", "Local AI hardware"),
    ("quality", "How good are local AI answers?", "Autobahn measures the quality and speed of AI models for different kinds of work.", "A capable model is able to follow a question, reason through a problem and produce useful, relevant results. Our recorded GSM8K measurements provide a specific measure of mathematical problem-solving quality alongside performance results. Different tasks need different strengths. Autobahn evaluates available models and continually improves the selection for the work and computer.", "models/", "Measured AI models"),
    ("context", "Can AI work with long documents?", "Autobahn manages the available memory for longer documents, conversations and simultaneous requests.", "An AI model's context is the amount of information it can process at once. More context lets a conversation draw on longer documents and histories. The available memory and model determine how much context a computer can support and how quickly it can answer. Autobahn balances working capacity and performance automatically.", "hardware/", "Local AI hardware"),
    ("setup", "How does Autobahn set up AI?", "Autobahn detects your hardware and prepares AI for your computer automatically.", "The processor, graphics hardware, memory and storage determine which models fit and how fast they can run. Autobahn finds suitable models, prepares the required components, uses existing downloads and maintains the setup. It continues to improve performance and model choice as newer options become available on Windows, macOS and Linux.", "get/", "Get Autobahn"),
    ("speed", "How fast is local AI?", "The computer, model, amount of text and number of simultaneous tasks determine response speed.", "Generation speed describes how quickly the answer appears. First-token latency measures the wait before it starts. Combined throughput describes how much work several simultaneous requests complete together. Autobahn measures these quantities and the quality of answers, then uses the results to improve the experience on each machine.", "benchmarks/", "Local AI benchmarks"),
    ("hardware-fit", "Can my computer run local AI?", "Autobahn detects a computer's hardware and finds the models that can run on it.", "Available system memory, graphics memory and processing speed influence both the size of the models and the work they can do. A desktop, laptop or workstation may need a different combination of model and engine. Autobahn automatically configures that combination, manages storage and keeps adapting it as the available AI improves.", "hardware/", "Hardware measurements"),
]


def guides():
    body = intro("Local AI for everyday work", "Personal assistance, organization, research and getting things done on your computer.")
    body += '<section class="section question-list">' + "".join(f'<a href="/autobahn/guides/{escape(slug, quote=True)}/"><h2>{escape(title)}</h2><p>{escape(description)}</p></a>' for slug, title, description, _, _, _ in GUIDES) + '</section>'
    page("guides/", "Local AI guides: everyday work, writing, research and privacy | Autobahn", "What local AI can do for writing, learning, documents, research and coding. Practical answers about privacy, quality, cost, convenience and hardware.", body)
    for slug, title, description, detail, next_path, next_label in GUIDES:
        next_link = f'<p>{local_link(next_path, next_label, "text-link")}</p>' if next_path != "get/" else ""
        body = intro(title, description) + f'<section class="section product-detail"><p>{escape(detail)}</p>{next_link}</section>'
        schema = [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": title, "acceptedAnswer": {"@type": "Answer", "text": description + " " + detail}}]}] if title.endswith("?") else None
        page(f"guides/{slug}/", f"{title} | Autobahn", description, body, article=True, schema=schema)


def get():
    body = intro("Get Autobahn", "Windows, macOS and Linux.")
    body += f'''<section class="section product-detail"><p>Autobahn alpha access is available through our community.</p>{button(DISCORD, 'Join Autobahn')}</section>'''
    page("get/", "Get Autobahn", "Autobahn for Windows, macOS and Linux. Access the Autobahn alpha through the community.", body)


def sitemap_target(url):
    """Map only canonical project URLs to index files within the output tree."""
    if not url.startswith(BASE):
        return None
    route = url[len(BASE):]
    if route and not re.fullmatch(r"(?:[a-zA-Z0-9_-]+/)+", route):
        return None
    target = OUT / route / "index.html"
    if not target.resolve().is_relative_to(OUT.resolve()):
        return None
    return target


def previous_sitemap_targets():
    sitemap = OUT / "sitemap.xml"
    if not sitemap.exists():
        return set()
    root = ET.parse(sitemap).getroot()
    return {
        target
        for loc in root.findall("{http://www.sitemaps.org/schemas/sitemap/0.9}url/{http://www.sitemaps.org/schemas/sitemap/0.9}loc")
        if loc.text and (target := sitemap_target(loc.text)) is not None
    }


def main():
    previous_targets = previous_sitemap_targets()
    home()
    method_metrics = evidence.measurement_summary([
        ("Input lengths", "512, 4K, 16K tokens"),
        ("Concurrent requests", "1, 2, 4, 6, 8, 16"),
        ("Math problem solving", "GSM8K"),
    ])
    body = intro("Measurement method", "") + f'<section class="section evidence-section">{evidence.contribution(button)}<h2>Benchmark workloads</h2>{method_metrics}<p>Conversation, writing, code editing and structured answers. We measure generation and prompt processing speed. The hardware determines how many parallel requests can run.</p></section>'
    page("benchmarks/method/", "How we measure local AI performance | Autobahn", "How Autobahn measures response time, prompt processing and answer generation under comparable conditions.", body, article=True)
    evidence.render(page, intro, button, BASE)
    guides()
    get()
    product_content.render(page, intro, local_link, link)
    current_targets = {target for url in PAGES if (target := sitemap_target(url)) is not None}
    for target in previous_targets - current_targets:
        if target.is_file() and not target.is_symlink():
            target.unlink()
            parent = target.parent
            while parent != OUT and parent.is_dir() and not any(parent.iterdir()):
                parent.rmdir()
                parent = parent.parent
    urls = "".join(f"  <url><loc>{url}</loc></url>\n" for url in PAGES)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n", encoding="utf-8")
    (OUT / "llms.txt").write_text(f"# Autobahn\n\n> {PRODUCT_HEADLINE}\n\nAutobahn automatically selects, sets up and continuously improves local AI for everyday work on Windows, macOS and Linux.\n\n## Features and guides\n\n- [Features]({BASE}features/)\n- [Local AI for everyday work]({BASE}guides/)\n- [Hardware]({BASE}hardware/)\n- [Models]({BASE}models/)\n- [Compare AI options]({BASE}compare/)\n- [Blog]({BASE}blog/)\n\n## First-party evidence\n\n- [Benchmarks]({BASE}benchmarks/)\n- [Method]({BASE}benchmarks/method/)\n", encoding="utf-8")
    (OUT / ".nojekyll").touch()
    print(f"Built {len(PAGES)} public pages in {OUT}")


if __name__ == "__main__":
    main()
