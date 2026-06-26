#!/usr/bin/env python3
"""Generate PROMPTS.md + prompts.csv from the prompt library below.

One ready-to-use prompt per AI tool. Edit DATA and re-run:  python3 build.py
"""
import csv

# (category, tool, website, use_case, prompt)
DATA = [
    # ---------------- writing ----------------
    ("writing", "ChatGPT", "https://chatgpt.com", "Any writing/analysis task",
     "You are my [senior copywriter]. Task: [what you need]. Context: [paste the relevant details]. "
     "Constraints: tone = [tone], audience = [audience], length = [length]. "
     "First ask me up to 3 clarifying questions if anything is unclear. Then deliver the [output format], "
     "and finish with 3 alternative angles I could take."),
    ("writing", "Claude", "https://claude.ai", "Long-form writing & reasoning",
     "I'm working on [document/decision]. Here is everything relevant: [paste notes/docs]. "
     "Think it through step by step, then: (1) summarize the key points, (2) flag gaps or risks, "
     "(3) draft [the deliverable] in [tone]. Keep it tight and skimmable with headers."),
    ("writing", "Grammarly", "https://grammarly.com", "Rewrite for clarity & tone",
     "Rewrite the text below to be [clearer / more concise / more confident / friendlier] for [audience], "
     "keeping my meaning and any technical terms intact. Then list the 3 biggest changes you made.\n\n[paste text]"),
    ("writing", "QuillBot", "https://quillbot.com", "Summarize & paraphrase",
     "Summarize the text below into [a 2-sentence TL;DR + 5 bullet points], then give me one version "
     "rewritten in a [formal / casual] tone.\n\n[paste text]"),
    ("writing", "Copy.ai", "https://copy.ai", "Marketing & sales copy",
     "Write [5] variations of [a Facebook ad / email subject line / product description] for [product], "
     "aimed at [audience]. Benefit to emphasize: [benefit]. Tone: [tone]. Keep each under [N] words and lead with the hook."),
    ("writing", "Sudowrite", "https://sudowrite.com", "Fiction & storytelling",
     "Continue this scene in the same voice and POV. Raise the tension and end on a small hook — don't resolve "
     "the conflict yet. Match my style.\n\n[paste your prose]"),

    # ---------------- meetings ----------------
    ("meetings", "Fireflies.ai", "https://fireflies.ai", "Recap a call (AskFred)",
     "Ask Fred about this meeting: 'Summarize the call in 3 bullets, list every action item as "
     "\"owner - task - due date\", and flag any open questions or decisions we didn't finish.'"),
    ("meetings", "Otter.ai", "https://otter.ai", "Meeting takeaways (Otter Chat)",
     "In Otter Chat: 'Give me the key takeaways, all action items with owners, and a one-paragraph recap "
     "I can send to anyone who missed the call.'"),
    ("meetings", "Fathom", "https://fathom.video", "Auto follow-up email",
     "Ask Fathom: 'Write a follow-up email summarizing what we agreed, the next steps, and who owns each — "
     "ready for me to send.'"),
    ("meetings", "tl;dv", "https://tldv.io", "Clip the best moments",
     "Ask tl;dv: 'Find the 3 most important moments of this call, clip them, and write a 5-bullet recap with timestamps.'"),
    ("meetings", "Granola", "https://granola.ai", "Clean up rough notes",
     "Enhance my notes into a clean shareable summary with three sections: Decisions, Action items "
     "(owner + due date), and Open questions.\n\n[your rough notes]"),

    # ---------------- video ----------------
    ("video", "Opus Clip", "https://opus.pro", "Long video -> viral clips",
     "From this video, find the [8] most viral-worthy moments, prioritizing [strong hooks / quotable lines / "
     "emotional peaks]. Make each a 9:16 clip with bold word-by-word captions and a punchy hook title."),
    ("video", "Descript", "https://descript.com", "Edit video by editing text",
     "Edit this transcript: remove all filler words and long pauses, tighten any rambling while keeping my "
     "meaning, and mark the 3 best pull-quotes I could turn into clips."),
    ("video", "CapCut", "https://capcut.com", "Script a short video",
     "Write a 30-second [talking-head] script about [topic] for [audience]. Hook in the first line, one core "
     "idea, and a CTA to [action]. Then suggest the on-screen text for each beat."),
    ("video", "Runway", "https://runwayml.com", "Generate cinematic shots",
     "Generate a [5]-second cinematic shot: [subject] in [setting], [camera move e.g. slow dolly-in], "
     "[lighting/mood], [lens look]. Photorealistic, no text or logos. Aspect [16:9]."),
    ("video", "HeyGen", "https://heygen.com", "AI spokesperson video",
     "Create a [30s] spokesperson video. Avatar: [style]. Spoken script: '[your script]'. Tone: confident and "
     "warm. Add captions. Background: [clean studio]."),
    ("video", "Synthesia", "https://synthesia.io", "Explainer / training video",
     "Write a [60s] explainer script on [topic] for [audience], structured Hook -> Problem -> Solution -> CTA, "
     "in plain spoken English for an AI presenter. Then note the visual or slide for each section."),
    ("video", "Captions", "https://captions.ai", "Talking-head short",
     "Script a [20s] talking-head about [topic]: a punchy hook line, 2 quick value points, 1 CTA. "
     "Conversational, first person. Then suggest 4 on-screen caption phrases to emphasize."),
    ("video", "Higgsfield", "https://higgsfield.ai", "Cinematic AI clip",
     "Generate a [5s] clip: [subject/action], [camera motion e.g. crash zoom / orbit], [mood + lighting], "
     "cinematic with subtle film grain, no on-screen text. Aspect 9:16."),

    # ---------------- image ----------------
    ("image", "Midjourney", "https://midjourney.com", "Best-in-class images",
     "[subject], [setting/action], [art style or photographer reference], [lighting], [color palette], [mood], "
     "shot on [lens] --ar [9:16] --style raw --v 6"),
    ("image", "Ideogram", "https://ideogram.ai", "Images with readable text",
     "A [poster/logo] with the text '[YOUR TEXT]' in [font style], [layout], [color palette], [overall style]. "
     "Clean and legible. --ar [1:1]"),
    ("image", "Leonardo.ai", "https://leonardo.ai", "Controllable image gen",
     "[subject], [style], [lighting], highly detailed, [mood]. Negative prompt: blurry, extra limbs, watermark, text. "
     "Model: [Leonardo Phoenix]. Aspect [3:4]."),
    ("image", "Adobe Firefly", "https://firefly.adobe.com", "Commercially-safe images",
     "[subject] in [style], [lighting], a commercially-safe image for [use case e.g. a website hero]. "
     "Leave empty space on the [left] for text. Aspect [16:9]."),
    ("image", "Krea", "https://krea.ai", "Real-time image gen",
     "[subject], [style], [mood], highly detailed. Iterate in real time toward [goal], then upscale to 4K."),

    # ---------------- design ----------------
    ("design", "Canva", "https://canva.com", "Design anything (Magic)",
     "Use Magic Design: 'Create a [Instagram carousel / presentation] about [topic] in a [orange and cream] "
     "brand style, [N] slides, bold headlines, minimal text per slide.'"),
    ("design", "Recraft", "https://recraft.ai", "Matching icon/illustration sets",
     "Generate a set of [6] matching [line icons] for [topic] — consistent stroke weight and style, [color], "
     "transparent background, export as SVG."),
    ("design", "Looka", "https://looka.com", "Logo & brand kit",
     "Brand name: [name]. Industry: [x]. Vibe: [modern / playful / premium]. Colors I like: [hex]. "
     "Generate logo concepts and a starter brand kit (fonts + palette)."),

    # ---------------- audio ----------------
    ("audio", "ElevenLabs", "https://elevenlabs.io", "Realistic voiceover",
     "Narrate this script in a [warm, confident] voice at a [moderate] pace, with natural emphasis on "
     "[key phrases] and a brief pause at each line break.\n\nScript: '[paste]'"),
    ("audio", "Suno", "https://suno.com", "Generate a full song",
     "[genre] song, [mood], around [tempo] BPM, theme: [topic]. Style reference (optional): [artist/vibe]. "
     "Catchy hook chorus. Lyrics: [paste, or 'write original lyrics about [topic]']."),
    ("audio", "Udio", "https://udio.com", "High-quality music gen",
     "[genre/style] track, [mood], [instrumentation], [tempo]. [Instrumental / with vocals about [topic]]. "
     "Radio-ready, high quality."),
    ("audio", "Murf", "https://murf.ai", "Narration & ad voiceover",
     "Generate a voiceover for [a 30s ad]. Voice: [professional, US, male/female]. Tone: [upbeat]. "
     "Emphasize [the offer] and add a short pause before the CTA.\n\nScript: '[paste]'"),
    ("audio", "Adobe Podcast", "https://podcast.adobe.com", "Studio-quality audio",
     "Recipe: run your raw recording through 'Enhance Speech' (strength ~[70%]) to strip room echo and noise. "
     "Before recording, use 'Mic Check' and adjust until it reads 'studio quality' in the green zone."),

    # ---------------- automation ----------------
    ("automation", "Zapier", "https://zapier.com", "Connect apps & automate",
     "Build a Zap: WHEN [trigger e.g. a new row in Google Sheets], THEN [action e.g. send a Slack message to "
     "#leads] using [these fields]. Add a filter so it only runs when [condition]."),
    ("automation", "Make", "https://make.com", "Visual multi-step workflows",
     "Create a scenario: trigger on [event], then [step 1] -> [step 2], with a router that branches when [X]. "
     "Map [these fields] between modules and handle errors by [retry / notify me]."),
    ("automation", "n8n", "https://n8n.io", "Self-hosted automation",
     "Design an n8n workflow: [trigger] -> HTTP request to [API] -> transform with a Function node -> store in "
     "[destination]. Schedule [every hour] and add error handling."),
    ("automation", "Gumloop", "https://gumloop.com", "No-code AI workflows",
     "Build a flow that takes [input], uses AI to [scrape / summarize / classify] it, and outputs [result] to "
     "[destination]. Run it across [a list of N items]."),
    ("automation", "Lindy", "https://lindy.ai", "AI agents for tasks",
     "Create an AI assistant that [monitors my inbox] and [drafts replies / books meetings] following these "
     "rules: [rules]. Always ask me before sending anything."),

    # ---------------- dev ----------------
    ("dev", "Cursor", "https://cursor.com", "AI-first code editor",
     "Refactor [file/function] to [goal e.g. extract the API calls into a service]. Keep behavior identical, "
     "match the existing style, add types, and show me a diff explaining the key changes."),
    ("dev", "GitHub Copilot", "https://github.com/features/copilot", "In-editor code (comment-driven)",
     "// Write a [function] that [does X], handles [edge cases] with [error handling].\n"
     "// Include doc comments and a couple of unit tests."),
    ("dev", "v0", "https://v0.dev", "Generate UI from a prompt",
     "Build a [responsive pricing page] with [3 tiers], a [FAQ accordion], and a [dark-mode toggle]. "
     "Use [Tailwind + shadcn/ui]. Clean and modern with a [orange] accent."),
    ("dev", "Bolt", "https://bolt.new", "Full-stack app in the browser",
     "Build a full-stack [todo app] with [auth], a [Postgres] database, and a REST API. Use [Next.js]. "
     "Keep it minimal but working, then deploy it."),
    ("dev", "Lovable", "https://lovable.dev", "Prompt-to-app builder",
     "Create a [landing page + waitlist] for [product]. Capture emails to [a database]. Sections: hero, "
     "features, FAQ, CTA. Brand colors: [hex]. Make it look premium."),
    ("dev", "Replit", "https://replit.com", "Build, run & host anywhere",
     "Build and run a [Python script / Discord bot] that [does X]. Set up dependencies and config, explain how "
     "to run it, then help me deploy it."),

    # ---------------- research ----------------
    ("research", "Perplexity", "https://perplexity.ai", "Cited answer engine",
     "Research [question]. Give me a structured answer with the key findings and the main viewpoints, cite every "
     "source, and use recent sources. Then list 3 follow-up questions worth asking."),
    ("research", "NotebookLM", "https://notebooklm.google.com", "Q&A over your own docs",
     "Using only the sources I uploaded: (1) summarize the main argument, (2) list the key facts with citations, "
     "(3) answer [my question], (4) generate study questions. Do not use outside knowledge."),
    ("research", "Consensus", "https://consensus.app", "Science-backed answers",
     "What does the research say about [claim/question]? Summarize the consensus, note where studies disagree, "
     "and give me the strongest evidence on each side."),
    ("research", "Elicit", "https://elicit.com", "Literature review",
     "Find and summarize the top studies on [topic]. For each: the research question, method, sample size, and "
     "key finding. Then synthesize what they collectively suggest."),

    # ---------------- productivity ----------------
    ("productivity", "Gamma", "https://gamma.app", "Decks, docs & sites",
     "Create a [10-slide] [pitch deck] on [topic] for [audience]. Flow: problem -> solution -> market -> "
     "product -> ask. Punchy headlines, minimal text, and suggest a visual for each slide. Style: [modern, bold]."),
    ("productivity", "Notion", "https://notion.com", "Workspace AI",
     "Notion AI: summarize this page into [3 bullets + action items], then create a table tracking [project "
     "tasks] with columns Task, Owner, Status, and Due date."),
    ("productivity", "Gemini", "https://gemini.google.com", "AI across Google apps",
     "Help me [draft/plan X] using my [Gmail / Docs / Calendar] context. Task: [task]. Keep it [tone] and "
     "format it as [output]. Ask me before taking any action."),
    ("productivity", "Motion", "https://usemotion.com", "AI auto-scheduler",
     "Plan my week from these tasks and deadlines: [paste]. Auto-schedule them around my meetings, protect "
     "[2 hours] of deep work each morning, and prioritize [the launch]."),

    # ---------------- marketing ----------------
    ("marketing", "vidIQ", "https://vidiq.com", "YouTube growth ideas",
     "Suggest [10] high-potential YouTube video ideas for a channel about [niche]. For each give a clickable "
     "title and a one-line hook, and prioritize [low-competition, high-search] topics."),
    ("marketing", "AdCreative.ai", "https://adcreative.ai", "High-converting ad creative",
     "Generate [5] ad creatives for [product] targeting [audience] on [Meta]. Headline + primary text + CTA for "
     "each. Emphasize [benefit]. Tone: [tone]."),
    ("marketing", "Taplio", "https://taplio.com", "Grow on LinkedIn",
     "Write [5] LinkedIn posts for [my niche] that build authority. Mix formats: a story, a how-to, a hot take, "
     "a list, and a question. Hook in line one. No hashtag spam."),

    # ---------------- data ----------------
    ("data", "Julius", "https://julius.ai", "Chat with your data",
     "Here is my dataset [upload]. Analyze [question], show the key trends with charts, flag any anomalies, and "
     "summarize 3 takeaways in plain English."),
    ("data", "Rows", "https://rows.com", "AI spreadsheet + live data",
     "Build a spreadsheet that pulls [data source] and calculates [metrics]. Add a summary section with [KPIs] "
     "and a chart, and refresh it [daily]."),

    # ---------------- web ----------------
    ("web", "Framer", "https://framer.com", "Design & publish a site",
     "Design a [landing page] for [product]: hero with [headline + CTA], a [features] section, [testimonials], "
     "[pricing], and a footer. Style: [modern, orange accent], mobile-friendly. Then publish it."),
    ("web", "Durable", "https://durable.co", "Business site in seconds",
     "Generate a business website for a [business type] named [name] in [location]. Services: [list]. "
     "Vibe: [professional / friendly]. Include a contact form and a clear CTA."),

    # ---------------- translation ----------------
    ("translation", "DeepL", "https://deepl.com", "High-accuracy translation",
     "Set formality to [formal], add any [brand/technical terms] to your glossary as [term] -> [translation], "
     "then translate the text below into [target language]. For polish, run the result through DeepL Write set "
     "to [target language].\n\n[paste text]"),
]

CATEGORY_ORDER = ["writing", "meetings", "video", "image", "design", "audio", "automation",
                  "dev", "research", "productivity", "marketing", "data", "web", "translation"]
EMOJI = {"writing": "✍️", "meetings": "🗓️", "video": "🎬", "image": "🎨", "design": "🖌️",
         "audio": "🎧", "automation": "⚙️", "dev": "💻", "research": "🔬", "productivity": "🚀",
         "marketing": "📣", "data": "📊", "web": "🌐", "translation": "🌍"}


def write_csv():
    with open("prompts.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Category", "Tool", "Website", "Use case", "Prompt"])
        for cat in CATEGORY_ORDER:
            for c, tool, site, use, prompt in [d for d in DATA if d[0] == cat]:
                w.writerow([c, tool, site, use, prompt])


def write_md():
    lines = [
        "# 🧠 The AI Prompt Library",
        "",
        f"A free, ready-to-use prompt for **every one of the {len(DATA)} AI tools** I cover on "
        "[@ty.prompts.ai](https://www.tiktok.com/@ty.prompts.ai). Find your tool, hit the **copy** "
        "button, swap the `[brackets]` for your details, paste, go. 🚀",
        "",
        "> Prefer a spreadsheet? Grab **[prompts.csv](./prompts.csv)** and import it into Google Sheets / Excel.",
        "",
        "## Jump to a category",
        "",
    ]
    for cat in CATEGORY_ORDER:
        count = len([d for d in DATA if d[0] == cat])
        anchor = cat
        lines.append(f"- {EMOJI[cat]} [{cat.capitalize()}](#{anchor}) ({count})")
    lines.append("")
    lines.append("---")
    for cat in CATEGORY_ORDER:
        lines.append("")
        lines.append(f'<a id="{cat}"></a>')
        lines.append(f"## {EMOJI[cat]} {cat.capitalize()}")
        for c, tool, site, use, prompt in [d for d in DATA if d[0] == cat]:
            lines.append("")
            lines.append(f"### [{tool}]({site})")
            lines.append(f"*{use}*")
            lines.append("")
            lines.append("```text")
            lines.append(prompt)
            lines.append("```")
        lines.append("")
        lines.append("[↑ back to top](#-the-ai-prompt-library)")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("**Free to use — no attribution required.** New tools drop on "
                 "[@ty.prompts.ai](https://www.tiktok.com/@ty.prompts.ai) — ⭐ the repo so you catch the updates.")
    lines.append("")
    with open("PROMPTS.md", "w") as f:
        f.write("\n".join(lines))


if __name__ == "__main__":
    write_csv()
    write_md()
    print(f"Generated prompts.csv + PROMPTS.md ({len(DATA)} prompts)")
