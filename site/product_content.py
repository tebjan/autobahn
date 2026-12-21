"""Product, comparison and blog pages for local review."""

from html import escape
import showcase
import json
import os
from pathlib import Path

import evidence


FEATURES = [
    ("personal-assistant", "Personal assistance and organization", "Organize your day, keep track of priorities, prepare for meetings and plan your everyday work with a personal local AI assistant.",
     "Autobahn is your personal AI assistant for the things that occupy your day. It helps bring notes, plans and priorities together, prepare for meetings and work through decisions.",
     "When there is a lot to keep track of, AI can help organize the information into a clear picture of what matters and what needs attention.",
     "Personal AI assistance and organization | Autobahn"),
    ("getting-work-done", "Email, calendars and documents", "Local AI assistance with email, calendar work, documents, files, web research and everyday tasks.",
     "Autobahn helps with the everyday work spread across your email, calendar, documents, files and the web. It can help prepare a reply, make sense of a discussion, bring relevant information together for a meeting or work through a practical task.",
     "Your AI helps move work forward, from understanding the information to preparing a useful result.",
     "Local AI for email, calendars and documents | Autobahn"),
    ("recurring-work", "Recurring work", "Get help with repeated work, regular research, meeting preparations and weekly reviews using your personal AI.",
     "Autobahn helps you keep up with recurring work, such as weekly reviews, regular research and meeting preparations. AI can take care of repeat tasks, organize information in a consistent format and bring the latest material together.",
     "Routine work takes less of your attention, leaving more time for decisions and projects.",
     "AI for recurring work and everyday routines | Autobahn"),
    ("research", "Research and understanding", "Compare sources, understand difficult material and identify questions for further research.",
     "Autobahn helps you compare sources, explain difficult passages and find unanswered questions. It can work through reports, long documents and research material, helping you understand the information and see how it relates to your work.",
     "Preparing for an important decision becomes easier when the main arguments, relevant facts and open questions are in view.",
     "Local AI for research and understanding | Autobahn"),
    ("create", "Create and build", "Develop drafts, explore ideas and work through coding problems on your computer.",
     "Autobahn helps develop ideas into drafts, explore creative approaches and understand or write code. It can help work through a technical problem, explain unfamiliar material and prepare different versions of the work.",
     "Writing, learning and building become part of the same AI workstation on your computer.",
     "Local AI for writing and coding | Autobahn"),
    ("across-devices", "AI across devices", "Chat on your phone using your home computer's AI models and computing power, and share resources across connected computers.",
     "Chat with your AI on your phone, powered by your computer at home.",
     "Autobahn connects the computers in your home and office, so you can share their AI models and computing power.",
     "Your own AI on your computers and phone | Autobahn"),
    ("private-ai", "Private, powerful AI", "Keep local AI processing on your computer while Autobahn manages models and memory.",
     "Local AI can process requests and documents directly on your computer. Autobahn selects models for the quality of their answers, response speed and the memory available on your machine. It installs and updates the models and continuously improves performance.",
     "Online tools and connected services have their own data policies.",
     "Private local AI | Autobahn"),
]

COMPARISONS = [
    ("local-vs-cloud", "Local AI vs cloud AI", "Compare where AI runs, what it costs and how local and cloud services handle your work.",
     "Local AI runs on your computer. Cloud AI processes requests on a service provider's hardware.",
     "AI running entirely on your computer does not incur a cloud inference fee. Your computer, electricity and storage still have costs. Cloud services can offer models beyond your computer's capacity. The provider sets its prices and data policies.",
     "Autobahn handles the model selection, installation and ongoing optimization that make local AI easier to use in everyday work.",
     "Local AI vs cloud AI | Autobahn"),
    ("workstation-vs-engine", "Managed AI workstation vs inference engine", "See how model selection, setup and maintenance differ between Autobahn and a standalone inference engine.",
     "An inference engine runs a model. Autobahn also selects models, sets them up for your hardware and improves performance over time.",
     "A standalone inference engine gives you control over model files and runtime settings. Autobahn manages those choices, making local AI part of the everyday work on your computer. Its performance and quality measurements guide ongoing improvements.",
     "",
     "Managed AI workstation vs inference engine | Autobahn"),
]

ARTICLES = [
    ("phone-ai", "Your AI on your phone", "Local AI chat on your phone with your home computer | Autobahn",
     "Chat on your phone using AI models and computing power from your computer at home.",
     ["Chat with Autobahn on your phone while your own computer at home runs the AI model.",
      "Your connected computers at home and in the office can share AI models and computing power. Autobahn brings them together so your AI is available across your devices."],
     "everyday-work.webp", "A person working at a computer at home", [("features/across-devices/", "AI across devices")]),
    ("introducing-autobahn", "Introducing Autobahn", "Introducing Autobahn | Local AI workstation",
     "Meet Autobahn, a local AI workstation for everyday work on your computer.",
     ["Autobahn brings your personal AI assistant and everyday work together on your computer. It helps organize your day, understand information, prepare work, research decisions and create. It can help with recurring tasks and the practical work that takes up your time.",
      "Autobahn detects your hardware, prepares AI models suited to your computer and continuously improves the experience as better models and engines become available."],
     "shared-work.webp", "People working in a shared office", [("features/", "Explore features")]),
    ("continuous-improvement", "Your AI keeps getting better", "Autobahn updates: faster local AI and better models | Autobahn",
     "Discover new models and performance improvements in Autobahn. Community benchmarks and ongoing research help improve AI for your computer.",
     ["Autobahn lets you know when a faster engine or a better AI model is available for your computer. Updates are easy to install in the app, with Autobahn taking care of the technical setup.",
      "These improvements come from our ongoing research and the benchmarks that people in the Autobahn community choose to run. Benchmarks use dedicated test workloads, and your everyday work stays private.",
      "Autobahn recommends models suited to your hardware. Different models can stay installed side by side, so you can compare them on your own work and decide for yourself which ones work best for you."],
     "everyday-work.webp", "A person working at a computer", [("benchmarks/", "Performance benchmarks")]),
    ("contribute-benchmarks", "Benchmark your computer with Autobahn", "Community benchmarks for faster local AI | Autobahn",
     "Your benchmark helps Autobahn improve local AI on your computer and on other people's hardware.",
     ["Every benchmark you contribute helps Autobahn improve performance on your computer and on other people's machines. Their measurements help improve yours, too.",
      "Every computer is different. Autobahn's specialized AI uses these shared measurements to find the best models and settings for each machine and get more performance out of its hardware.",
      "When you start a benchmark, Autobahn shares the result with our team. We publish reviewed summaries so everyone can see how AI performs on different computers. The underlying reports stay private."],
     "", "", [("benchmarks/", "Performance benchmarks"), ("https://discord.gg/A2TcnRJXmQ", "Join Autobahn community")]),
]


def render(page, intro, local_link, link):
    def paragraphs(values):
        return "".join(f"<p>{escape(value)}</p>" for value in values if value)

    def listing(items):
        return '<section class="section question-list">' + "".join(
            f'<a href="/autobahn/{escape(path, quote=True)}"><h2>{escape(title)}</h2><p>{escape(desc)}</p></a>'
            for path, title, desc in items
        ) + '</section>'

    def actions(items):
        return '<div class="story-links">' + "".join(
            link(path, label) if path.startswith("https://") else local_link(path, label)
            for path, label in items
        ) + '</div>'

    def benchmark_visual():
        source = Path(os.environ["AUTOBAHN_WEBSITE_DATA_DIR"]) / "official-measurements.json"
        runs = [run for run in json.loads(source.read_text(encoding="utf-8"))["runs"] if run["engine"] == "Autobahn"]
        for run in runs:
            if run["model"] == "Qwen3.8-27B Swift":
                run["model"] = "Qwen3.8 27B"
        # Reuse the public overview's first consolidated chart.
        chart = evidence.measurement_chart(runs, overview=True).split("</section>", 1)[0]
        if not chart:
            return ""
        return chart + "</section>"

    features = [(f"features/{item[0]}/", item[1], item[2]) for item in FEATURES]
    feature_preview = showcase.figure("agent", "A personal assistant in Autobahn", "feature-overview-visual")
    feature_links = ''.join(f'<a href="/autobahn/{escape(path, quote=True)}"><h2>{escape(title)}</h2><p>{escape(desc)}</p></a>' for path, title, desc in features)
    page("features/", "Local AI features | Autobahn", "Personal assistance, email, calendars, recurring work, research, writing and coding with your own local AI workstation.",
         intro("What Autobahn can do for you", "") + f'<section class="section feature-overview"><div class="question-list feature-list">{feature_links}</div>{feature_preview}</section>')
    feature_views = {
        "personal-assistant": ("agent", "A personal assistant in Autobahn"),
        "getting-work-done": ("quotes", "Comparing workshop quotes in Autobahn"),
        "recurring-work": ("workflows", "A recurring project workflow in Autobahn"),
        "across-devices": ("devices", "Computers and a phone connected to Autobahn"),
    }
    for slug, title, desc, first, second, seo in FEATURES:
        view = feature_views.get(slug)
        visual = showcase.figure(*view, "feature-visual") if view else ""
        content = paragraphs([first, second]) + '<p>' + local_link("features/", "Local AI features", "text-link") + '</p>'
        body = intro(title, "") + f'<section class="section {"feature-detail" if visual else "prose"}"><div class="feature-copy">{content}</div>{visual}</section>'
        page(f"features/{slug}/", seo, desc, body, breadcrumbs=[("features/", "Features")])

    comparisons = [(f"compare/{item[0]}/", item[1], item[2]) for item in COMPARISONS]
    page("compare/", "Compare local AI options | Autobahn", "Compare local and cloud AI, and see how a managed workstation differs from a standalone inference engine.",
         intro("Compare AI options", "") + listing(comparisons))
    for slug, title, desc, first, second, third, seo in COMPARISONS:
        body = intro(title, "") + '<section class="section prose">' + paragraphs([first, second, third]) + actions([("guides/privacy/", "Local AI and privacy")]) + '</section>'
        page(f"compare/{slug}/", seo, desc, body, breadcrumbs=[("compare/", "Compare")])

    featured = ARTICLES[0]
    featured_link = f'<a class="blog-feature" href="/autobahn/blog/{escape(featured[0], quote=True)}/"><div class="blog-feature-copy"><time class="blog-date" datetime="2026-12-21">December 21, 2026</time><h2>{escape(featured[1])}</h2><p>{escape(featured[3])}</p></div><img src="/autobahn/assets/{escape(featured[5], quote=True)}" alt="{escape(featured[6], quote=True)}" width="1500" height="1000"></a>'
    other_articles = "".join(f'<a class="blog-entry" href="/autobahn/blog/{escape(item[0], quote=True)}/"><div><time class="blog-date" datetime="2026-12-21">December 21, 2026</time><h2>{escape(item[1])}</h2><p>{escape(item[3])}</p></div>' + (f'<img src="/autobahn/assets/{escape(item[5], quote=True)}" alt="{escape(item[6], quote=True)}" loading="lazy">' if item[5] else '') + '</a>' for item in ARTICLES[1:])
    page("blog/", "Autobahn blog", "Read about AI across your phone and computers, continuous improvement and community benchmarks.",
         intro("Blog", "") + '<section class="blog-index">' + featured_link + '<div class="blog-more">' + other_articles + '</div><p class="blog-releases">' + link("https://github.com/tebjan/autobahn/releases", "Release notes") + '</p></section>')
    for slug, title, seo, desc, paragraphs_text, image, alt, links in ARTICLES:
        if slug == "phone-ai" and (app_visual := showcase.figure("devices", "Computers and a phone connected to Autobahn", "article-showcase")):
            visual = app_visual
        elif slug == "introducing-autobahn" and (app_visual := showcase.figure("planning", "Autobahn helping organize a day", "article-showcase")):
            visual = app_visual
        elif image:
            visual = f'<figure class="article-visual"><img src="/autobahn/assets/{image}" alt="{escape(alt, quote=True)}" loading="lazy"></figure>'
        else:
            visual = '<div class="article-visual">' + benchmark_visual() + '</div>'
        body = intro(title, "") + '<p class="article-meta"><time datetime="2026-12-21">December 21, 2026</time></p>' + visual
        body += '<section class="section prose article-body">' + paragraphs(paragraphs_text) + actions(links) + '</section>'
        page(f"blog/{slug}/", seo, desc, body, article=True, breadcrumbs=[("blog/", "Blog")],
             schema=[{"@type": "Article", "headline": title, "description": desc, "datePublished": "2026-12-21"}])
