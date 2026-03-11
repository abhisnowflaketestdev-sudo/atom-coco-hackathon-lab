import streamlit as st

st.set_page_config(
    page_title="Team ATOM CoCo Hackathon Lab",
    page_icon="https://www.snowflake.com/wp-content/themes/flavor/flavor/favicon-32x32.png",
    layout="wide",
    initial_sidebar_state="expanded",
)

SNOWFLAKE_BLUE = "#29B5E8"
SNOWFLAKE_DARK = "#0D1B2A"
SNOWFLAKE_DARKER = "#091420"
SNOWFLAKE_LIGHT_BLUE = "#71C8E8"
SNOWFLAKE_WHITE = "#FFFFFF"
ACCENT_GREEN = "#2ECC71"
ACCENT_ORANGE = "#F39C12"
ACCENT_PURPLE = "#A78BFA"

st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    .stApp {{
        background-color: {SNOWFLAKE_DARK};
        font-family: 'Inter', sans-serif;
    }}

    h1, h2, h3, h4, h5, h6 {{
        font-family: 'Inter', sans-serif !important;
        color: {SNOWFLAKE_WHITE} !important;
    }}

    p, li, span, div {{
        color: #CBD5E1 !important;
    }}

    .hero-banner {{
        background: linear-gradient(135deg, {SNOWFLAKE_DARKER} 0%, #1B2F4B 50%, {SNOWFLAKE_DARK} 100%);
        border: 1px solid rgba(41, 181, 232, 0.2);
        border-radius: 16px;
        padding: 2.5rem 3rem;
        margin-bottom: 2rem;
        position: relative;
        overflow: hidden;
    }}

    .hero-banner::before {{
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, {SNOWFLAKE_BLUE}, {SNOWFLAKE_LIGHT_BLUE}, {SNOWFLAKE_BLUE});
    }}

    .hero-title {{
        font-size: 2.2rem;
        font-weight: 800;
        color: {SNOWFLAKE_WHITE} !important;
        margin-bottom: 0.5rem;
        letter-spacing: -0.02em;
    }}

    .hero-subtitle {{
        font-size: 1.1rem;
        color: {SNOWFLAKE_LIGHT_BLUE} !important;
        font-weight: 400;
    }}

    .section-card {{
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(41, 181, 232, 0.15);
        border-radius: 12px;
        padding: 1.5rem 2rem;
        margin-bottom: 1.5rem;
    }}

    .section-header {{
        font-size: 1.4rem;
        font-weight: 700;
        color: {SNOWFLAKE_WHITE} !important;
        margin-bottom: 1rem;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid rgba(41, 181, 232, 0.3);
    }}

    .callout-box {{
        background: rgba(41, 181, 232, 0.08);
        border-left: 4px solid {SNOWFLAKE_BLUE};
        border-radius: 0 8px 8px 0;
        padding: 1rem 1.5rem;
        margin: 1rem 0;
    }}

    .callout-box p {{
        color: {SNOWFLAKE_LIGHT_BLUE} !important;
        font-weight: 500;
    }}

    .warning-box {{
        background: rgba(243, 156, 18, 0.08);
        border-left: 4px solid {ACCENT_ORANGE};
        border-radius: 0 8px 8px 0;
        padding: 1rem 1.5rem;
        margin: 1rem 0;
    }}

    .success-box {{
        background: rgba(46, 204, 113, 0.08);
        border-left: 4px solid {ACCENT_GREEN};
        border-radius: 0 8px 8px 0;
        padding: 1rem 1.5rem;
        margin: 1rem 0;
    }}

    .purple-box {{
        background: rgba(167, 139, 250, 0.08);
        border-left: 4px solid {ACCENT_PURPLE};
        border-radius: 0 8px 8px 0;
        padding: 1rem 1.5rem;
        margin: 1rem 0;
    }}

    .prompt-block {{
        background: #1A2332;
        border: 1px solid rgba(41, 181, 232, 0.3);
        border-radius: 10px;
        padding: 1.2rem 1.5rem;
        margin: 1rem 0;
        font-family: 'SF Mono', 'Fira Code', monospace;
        font-size: 0.9rem;
        line-height: 1.6;
        position: relative;
    }}

    .prompt-block p {{
        color: #E2E8F0 !important;
    }}

    .prompt-label {{
        position: absolute;
        top: -10px;
        left: 12px;
        background: {SNOWFLAKE_BLUE};
        color: {SNOWFLAKE_WHITE} !important;
        font-size: 0.7rem;
        font-weight: 700;
        padding: 2px 10px;
        border-radius: 4px;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }}

    .screenshot-placeholder {{
        background: rgba(255, 255, 255, 0.02);
        border: 2px dashed rgba(41, 181, 232, 0.3);
        border-radius: 10px;
        padding: 2rem;
        text-align: center;
        margin: 1rem 0;
        min-height: 120px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    }}

    .screenshot-placeholder .icon {{
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }}

    .screenshot-placeholder .label {{
        color: rgba(41, 181, 232, 0.6) !important;
        font-size: 0.85rem;
        font-style: italic;
    }}

    .step-number {{
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 32px;
        height: 32px;
        background: {SNOWFLAKE_BLUE};
        color: {SNOWFLAKE_WHITE} !important;
        border-radius: 50%;
        font-weight: 700;
        font-size: 0.9rem;
        margin-right: 0.75rem;
    }}

    .tier-badge {{
        display: inline-block;
        padding: 3px 12px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 0.5rem;
    }}

    .tier-starter {{ background: rgba(46, 204, 113, 0.2); color: {ACCENT_GREEN} !important; border: 1px solid {ACCENT_GREEN}; }}
    .tier-builder {{ background: rgba(41, 181, 232, 0.2); color: {SNOWFLAKE_BLUE} !important; border: 1px solid {SNOWFLAKE_BLUE}; }}
    .tier-poc {{ background: rgba(167, 139, 250, 0.2); color: {ACCENT_PURPLE} !important; border: 1px solid {ACCENT_PURPLE}; }}

    div[data-testid="stSidebar"] {{
        background-color: {SNOWFLAKE_DARKER};
        border-right: 1px solid rgba(41, 181, 232, 0.15);
    }}

    .stTabs [data-baseweb="tab-list"] {{
        gap: 0;
        background-color: rgba(0,0,0,0.2);
        border-radius: 8px;
        padding: 4px;
    }}

    .stTabs [data-baseweb="tab"] {{
        border-radius: 6px;
        color: #94A3B8 !important;
        padding: 8px 16px;
        font-weight: 500;
    }}

    .stTabs [aria-selected="true"] {{
        background-color: rgba(41, 181, 232, 0.2) !important;
        color: {SNOWFLAKE_WHITE} !important;
    }}

    code {{
        background: rgba(41, 181, 232, 0.1) !important;
        color: {SNOWFLAKE_LIGHT_BLUE} !important;
        padding: 2px 6px;
        border-radius: 4px;
    }}

    .capability-card {{
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(41,181,232,0.12);
        border-radius: 10px;
        padding: 1.2rem 1.5rem;
        margin-bottom: 1rem;
        transition: border-color 0.2s;
    }}

    .capability-card:hover {{
        border-color: rgba(41,181,232,0.4);
    }}

    .capability-icon {{
        font-size: 1.8rem;
        margin-bottom: 0.5rem;
    }}

    .capability-title {{
        color: {SNOWFLAKE_WHITE} !important;
        font-weight: 700;
        font-size: 1rem;
        margin-bottom: 0.4rem;
    }}

    .capability-examples {{
        font-size: 0.85rem;
        color: #94A3B8 !important;
    }}
</style>
""", unsafe_allow_html=True)


def hero_banner(title, subtitle):
    st.markdown(f"""
    <div class="hero-banner">
        <div class="hero-title">{title}</div>
        <div class="hero-subtitle">{subtitle}</div>
    </div>
    """, unsafe_allow_html=True)


def callout(text):
    st.markdown(f'<div class="callout-box"><p>{text}</p></div>', unsafe_allow_html=True)


def warning(text):
    st.markdown(f'<div class="warning-box"><p>{text}</p></div>', unsafe_allow_html=True)


def success(text):
    st.markdown(f'<div class="success-box"><p>{text}</p></div>', unsafe_allow_html=True)


def purple_box(text):
    st.markdown(f'<div class="purple-box"><p>{text}</p></div>', unsafe_allow_html=True)


def prompt_block(label, text):
    escaped = text.replace("\n", "<br>")
    st.markdown(f"""
    <div class="prompt-block">
        <span class="prompt-label">{label}</span>
        <p style="margin-top: 0.5rem;">{escaped}</p>
    </div>
    """, unsafe_allow_html=True)


def screenshot_placeholder(description, when_to_capture=""):
    extra = f'<div class="label">Capture: {when_to_capture}</div>' if when_to_capture else ""
    st.markdown(f"""
    <div class="screenshot-placeholder">
        <div class="icon">📸</div>
        <div class="label">{description}</div>
        {extra}
    </div>
    """, unsafe_allow_html=True)


def step_header(number, title):
    st.markdown(f"""
    <h4><span class="step-number">{number}</span> {title}</h4>
    """, unsafe_allow_html=True)


def tier_badge(tier):
    return f'<span class="tier-badge tier-{tier}">{tier}</span>'


def capability_card(icon, title, examples):
    examples_html = "".join(f"<div>• {e}</div>" for e in examples)
    st.markdown(f"""
    <div class="capability-card">
        <div class="capability-icon">{icon}</div>
        <div class="capability-title">{title}</div>
        <div class="capability-examples">{examples_html}</div>
    </div>
    """, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# FULL MARKDOWN EXPORT
# ---------------------------------------------------------------------------
FULL_MARKDOWN = r"""# Team ATOM CoCo Hackathon -- Cortex Code Enablement Lab

> **Date:** 25 March 2026 | **Duration:** 40 min (14:10--14:50) | **Audience:** AE/SE mixed teams

---

## 1. Overview & Objectives

Cortex Code (CoCo) is Snowflake's AI coding agent. You talk to it in natural language; it writes SQL, builds pipelines, creates apps, deploys agents, and manages Snowflake objects -- all while respecting your roles and permissions.

**Goal:** By the end of this session you will have (1) a working understanding of what CoCo can do, (2) hands-on experience using it, and (3) a seed idea for your hackathon POC.

---

## 2. What is Cortex Code?

### 30-Second Definition

> Cortex Code is Snowflake's AI coding agent -- like having a fast, knowledgeable data engineer on the team who already knows your data, your roles, and your best practices.

- **Snowflake-native:** Understands RBAC, schemas, semantic views, and best practices
- **Delivered in Snowsight (Preview), CLI (GA Feb 2026), and Desktop (internal)**
- Powered by Anthropic's Claude, extended with Snowflake-specific intelligence
- Used by Braze, LendingTree, United Rentals, WHOOP, dentsu, and more

### WHO / HOW / WHY

| | |
|---|---|
| **WHO** | Data engineers, analytics engineers, admins, ML builders -- and AEs/SEs who want to work faster |
| **HOW** | Natural language prompts in Snowsight or CLI. Fix SQL (~58%), Explore (~29%), Write code (~8%), Build apps (~2%) |
| **WHY** | Faster time-to-value. Snowflake-native context. Security within the boundary. Scales expertise across the team. |

### Snowsight vs CLI

| | Snowsight | CLI |
|---|---|---|
| **Best for** | SQL, data exploration, admin tasks | Multi-file projects, dbt, Streamlit, agents |
| **Needs** | Browser + Snowflake account | Terminal + `cortex` CLI installed |
| **Cost** | Free (Preview) | Pay-per-token (GA) |
| **Today's lab** | **Primary** | Optional for SEs |

### How is CoCo Different from Cursor / Copilot?

| Capability | Cortex Code | Generic AI Tools |
|---|---|---|
| Knows your schemas, roles, warehouses | Native | Manual copy-paste |
| Generates correct Snowflake SQL | Built-in | Often wrong syntax |
| Respects RBAC and permissions | Automatic | Unaware |
| Deploys Streamlit, Notebooks, Tasks | One command | Not possible |
| Extensible with Skills & AGENTS.md | Ecosystem | Generic only |

---

## 3. What Can CoCo Actually Build?

### A. SQL & Analytics
Write, fix, optimize, and explain queries. Explore schemas. Generate commented SQL for non-technical users.

### B. Data Pipelines (End-to-End)
Build RAW -> CONFORMED -> CONSUMPTION layers. Create Snowpipe ingestion, Dynamic Tables, dbt projects with tests.

### C. Semantic Views & Cortex Analyst
Create semantic views from tables, add dimensions/metrics/synonyms, audit, and enable natural-language-to-SQL for business users.

### D. Cortex Agents
Build AI agents that route between structured (Analyst) and unstructured (Search) data. Evaluate, debug, and deploy to Snowflake Intelligence.

### E. Streamlit Apps
Generate and deploy data apps, dashboards, and forms directly to Snowflake. From FinOps dashboards to customer preference forms.

### F. Account Admin & FinOps
Find PII, audit privileges, show role hierarchies, analyze credit consumption, clean up unused resources, optimize query performance.

---

## 4. Prerequisites

### For Everyone (Required)
- Browser access to Snowsight in the shared demo account
- Cortex Code enabled (CoCo icon visible in bottom-right)
- Required roles: `SNOWFLAKE.COPILOT_USER` + `SNOWFLAKE.CORTEX_USER`
- Cross-region inference enabled

### For SEs (Optional)
```bash
curl -LsS https://ai.snowflake.com/static/cc-scripts/install.sh | sh
cortex --version
```

---

## 5. Setup & Sanity Check

1. Log into Snowsight and switch to the shared demo account
2. Open Cortex Code (icon in bottom-right)
3. Run this sanity prompt:

```
Sanity check: tell me which database and schema I'm connected to, what role I'm using, and whether you can see an ATOM_HACKATHON database.
```

4. Confirm you see your database, schema, and role

### Troubleshooting
- **Can't see CoCo icon?** Account may have Copilot disabled -- contact admin
- **"Model not available"?** Run: `ALTER ACCOUNT SET CORTEX_ENABLED_CROSS_REGION = 'AWS_US';`
- **"Permission denied"?** Admin needs to grant SNOWFLAKE.COPILOT_USER and SNOWFLAKE.CORTEX_USER
- **Still stuck?** Pair up with someone who has it working

---

## 6. Prompting Guide -- RICCE

| Letter | Stands For | Example |
|---|---|---|
| **R** | Role | "You are my pipeline analyst." |
| **I** | Input | "Use tables in the ATOM_HACKATHON database." |
| **C** | Context | "I'm an AE with ~20 enterprise accounts." |
| **C** | Constraints | "Keep it to 5 bullets, no SQL yet." |
| **E** | End state | "Give me a checklist I can follow every Monday." |

### 5 Tips
1. Start with natural language -- only ask for SQL when needed
2. Tell it your role and objective -- context leads to better results
3. Ask for small steps -- "First summarise; then write one query; then improve"
4. Let it explain errors -- paste the error and say "Explain and fix"
5. End with "make this reusable" -- ask for comments, naming, and docs

---

## 7. Hands-On Exercises

### Exercise A: Explore & Query (Starter -- 5 min)
Paste into CoCo in Snowsight:
```
Show me all the tables in the ATOM_HACKATHON database. For each table, tell me: the row count, what it contains, and one interesting question I could answer with it.
```
Then pick a question and ask CoCo to write the SQL.

### Exercise B: Build a Semantic View (Builder -- 15 min)
```
Using the semantic-view skill, create a semantic view from the tables in ATOM_HACKATHON.PUBLIC. Call it SALES_ANALYTICS so our sales team can ask natural-language questions about pipeline, accounts, and activity.
```
Then test it with sample questions.

### Exercise C: Build a POC (Advanced -- 20 min)
Choose one:
- **Cortex Agent:** Build an agent that answers questions about the ATOM_HACKATHON data using your semantic view
- **Streamlit App:** Build a dashboard or form app on top of ATOM_HACKATHON data
- **Pipeline Automation:** Build a dbt project or Dynamic Table pipeline for the dataset

---

## 8. Extensibility -- Skills, AGENTS.md, MCP

- **Skills** = reusable playbooks (SKILL.md files) that encode multi-step workflows
- **AGENTS.md** = persistent instructions for CoCo (project rules, naming conventions, etc.)
- **MCP** = Model Context Protocol for connecting external tools (Jira, GitHub, Slack, etc.)

---

## 9. Wrap-Up & Next Steps

### What you did:
- Learned what CoCo can build (6 categories)
- Used Cortex Code in Snowsight hands-on
- Created a seed for your hackathon POC

### What's next:
1. Use your exercise output as your **hackathon project seed**
2. Pitch it in the **Brainstorm Session** (14:50)
3. Build it in the **Build Sprint** (15:30--17:00)
4. Demo at the **Showcase** (17:00)

### Resources
| Resource | Link |
|---|---|
| Cortex Code Docs | https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code |
| CoCo in Snowsight | https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code-snowsight |
| CoCo CLI Docs | https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code-cli |
| Semantic Views | https://docs.snowflake.com/en/user-guide/views-semantic/overview |
| Cortex Agents | https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents |
| Slack | #feat-cortex-code-cli |
"""


# ---------------------------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown(f"""
    <div style="text-align: center; padding: 1rem 0;">
        <div style="font-size: 1.5rem; font-weight: 800; color: {SNOWFLAKE_WHITE};">ATOM</div>
        <div style="font-size: 0.75rem; color: {SNOWFLAKE_LIGHT_BLUE}; letter-spacing: 0.1em;">COCO HACKATHON LAB</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    nav = st.radio(
        "Navigate",
        [
            "1. Overview",
            "2. What is CoCo?",
            "3. What Can CoCo Build?",
            "4. Prerequisites",
            "5. Setup & Sanity Check",
            "6. Prompting Guide",
            "7. Exercises",
            "8. Extensibility",
            "9. Wrap-Up & Resources",
            "Export Markdown",
        ],
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.markdown(f"""
    <div style="font-size: 0.75rem; color: rgba(255,255,255,0.3); text-align: center;">
        25 March 2026<br>14:10 - 14:50<br>40 minutes
    </div>
    """, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# PAGES
# ---------------------------------------------------------------------------

if nav == "1. Overview":
    hero_banner(
        "Team ATOM CoCo Hackathon",
        "Cortex Code Enablement Lab &mdash; 25 March 2026"
    )

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
        <div class="section-card" style="text-align: center;">
            <div style="font-size: 2.5rem; color: {SNOWFLAKE_WHITE} !important;">40</div>
            <div style="font-size: 0.85rem; color: {SNOWFLAKE_LIGHT_BLUE} !important;">minutes</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="section-card" style="text-align: center;">
            <div style="font-size: 2.5rem; color: {SNOWFLAKE_WHITE} !important;">AE+SE</div>
            <div style="font-size: 0.85rem; color: {SNOWFLAKE_LIGHT_BLUE} !important;">mixed pairs</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="section-card" style="text-align: center;">
            <div style="font-size: 2.5rem; color: {SNOWFLAKE_WHITE} !important;">3</div>
            <div style="font-size: 0.85rem; color: {SNOWFLAKE_LIGHT_BLUE} !important;">exercise tiers</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown(f"""
        <div class="section-card" style="text-align: center;">
            <div style="font-size: 2.5rem; color: {SNOWFLAKE_WHITE} !important;">1</div>
            <div style="font-size: 0.85rem; color: {SNOWFLAKE_LIGHT_BLUE} !important;">POC seed built</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### What is this?")
    st.markdown("""
    **Cortex Code (CoCo) is Snowflake's AI coding agent.** You talk to it in natural language;
    it writes SQL, builds data pipelines, creates apps, deploys AI agents, and manages Snowflake
    objects -- all while respecting your roles and permissions. No deep coding knowledge required.
    """)

    callout(
        "This isn't just about writing queries. CoCo can build <strong>end-to-end data platforms</strong>, "
        "<strong>Streamlit apps</strong>, <strong>semantic views</strong>, and <strong>AI agents</strong> -- "
        "all from natural language prompts."
    )

    st.markdown("### Session Goals")
    st.markdown("""
    1. **Understand** what CoCo is and the full range of what it can build
    2. **Experience** it hands-on in Snowsight with guided exercises
    3. **Create** a seed idea for your team's hackathon POC
    """)

    st.markdown("### Agenda (40 min)")
    st.markdown("""
    | Time | Block | Duration |
    |---|---|---|
    | 14:10 | What is CoCo? + Features Overview | 10 min |
    | 14:20 | Prerequisites, Setup & Prompting Guide | 5 min |
    | 14:25 | Hands-On Exercises (3 tiers) | 20 min |
    | 14:45 | Extensibility, Wrap-Up & Next Steps | 5 min |
    """)


elif nav == "2. What is CoCo?":
    hero_banner("What is Cortex Code?", "The 30-second version for AEs and SEs")

    callout(
        "<strong>Cortex Code is Snowflake's AI coding agent</strong> &mdash; "
        "like having a fast, knowledgeable data engineer on the team who already knows "
        "your data, your roles, and your best practices."
    )

    st.markdown("""
    - **Snowflake-native:** Understands RBAC, schemas, semantic views, query history, and costs
    - **Delivered in Snowsight (Preview) and CLI (GA Feb 3, 2026)**, plus CoCo Desktop (internal)
    - **Powered by Anthropic's Claude**, extended with Snowflake-specific intelligence
    - **Customers using it:** Braze, LendingTree, United Rentals, WHOOP, dentsu, TextNow, Shelter Mutual
    """)

    st.markdown("---")

    st.markdown("### WHO / HOW / WHY")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""
        <div class="section-card">
            <div style="color: {SNOWFLAKE_BLUE} !important; font-weight: 700; font-size: 1.1rem; margin-bottom: 0.5rem;">WHO</div>
            <p>Data engineers, analytics engineers, admins, ML builders &mdash; and <strong>AEs/SEs who want to work faster</strong></p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="section-card">
            <div style="color: {SNOWFLAKE_BLUE} !important; font-weight: 700; font-size: 1.1rem; margin-bottom: 0.5rem;">HOW</div>
            <p>Natural language prompts in Snowsight or CLI<br><br>Fix SQL (~58%) | Explore (~29%) | Write code (~8%) | Build apps (~2%)</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="section-card">
            <div style="color: {SNOWFLAKE_BLUE} !important; font-weight: 700; font-size: 1.1rem; margin-bottom: 0.5rem;">WHY</div>
            <p>Faster time-to-value. Snowflake-native context. Security within the boundary. Scales expertise across the team.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### Snowsight vs CLI")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class="section-card">
            <div style="color: {SNOWFLAKE_BLUE} !important; font-weight: 700; margin-bottom: 0.5rem;">CoCo in Snowsight</div>
            <p><strong>Best for:</strong> SQL development, data exploration, admin tasks, quick helpers</p>
            <p><strong>Needs:</strong> Browser + Snowflake account</p>
            <p><strong>Cost:</strong> Free during Preview</p>
            <p><strong>Today's lab:</strong> Primary experience</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="section-card">
            <div style="color: {ACCENT_GREEN} !important; font-weight: 700; margin-bottom: 0.5rem;">CoCo CLI</div>
            <p><strong>Best for:</strong> Multi-file projects, dbt, Streamlit, agents, git workflows</p>
            <p><strong>Needs:</strong> Terminal + <code>cortex</code> CLI installed</p>
            <p><strong>Cost:</strong> Pay-per-token (GA)</p>
            <p><strong>Today's lab:</strong> Optional for SEs</p>
        </div>
        """, unsafe_allow_html=True)

    screenshot_placeholder(
        "Side-by-side: CoCo in Snowsight panel vs CoCo CLI in terminal",
        "Before the session"
    )

    st.markdown("---")

    st.markdown("### How is CoCo Different from Cursor / Copilot?")

    callout("<strong>The differentiator: enterprise data context, not just code intelligence.</strong>")

    st.markdown("""
    | Capability | Cortex Code | Generic AI Tools |
    |---|---|---|
    | Knows your schemas, roles, warehouses | Native | Manual copy-paste |
    | Generates correct Snowflake SQL | Built-in | Often wrong syntax |
    | Respects RBAC and permissions | Automatic | Unaware |
    | Deploys Streamlit, dbt, Notebooks, Tasks | One command | Not possible |
    | Extensible with Skills & AGENTS.md | Ecosystem | Generic only |
    | Understands costs, query history, catalog | Built-in | No access |
    """)

    st.markdown("---")

    st.markdown("### Key Concepts")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class="section-card">
            <div style="color: {SNOWFLAKE_BLUE} !important; font-weight: 700; margin-bottom: 0.5rem;">Agent = Your AI Teammate</div>
            <p>CoCo plans multi-step workflows, runs SQL, inspects objects, updates files, and checks results. It asks for confirmation before destructive actions.</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="section-card">
            <div style="color: {ACCENT_GREEN} !important; font-weight: 700; margin-bottom: 0.5rem;">Skill = Reusable Playbook</div>
            <p>SKILL.md files that encode opinionated multi-step workflows. E.g., "create-semantic-view", "optimize-agent", "audit-account".</p>
        </div>
        """, unsafe_allow_html=True)


elif nav == "3. What Can CoCo Build?":
    hero_banner("What Can CoCo Build?", "Six categories of capabilities -- with real-world examples")

    callout(
        "CoCo is <strong>not just a query helper</strong>. It can build end-to-end data platforms, "
        "deploy AI agents, create Streamlit apps, and automate account administration -- all from natural language."
    )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        capability_card(
            "1.",
            "SQL & Analytics",
            [
                "Write, fix, optimize, and explain SQL queries",
                "Explore schemas and discover tables",
                "Generate commented SQL for non-technical users",
                '"Explain why this query is slow and optimize it"',
            ]
        )

        capability_card(
            "2.",
            "End-to-End Data Pipelines",
            [
                "Build RAW -> CONFORMED -> CONSUMPTION layers",
                "Create Snowpipe ingestion from S3",
                "Set up Dynamic Tables with incremental refresh",
                "Create full dbt projects with models, tests, and DAGs",
                "Slalom built a complete order management platform via prompts",
            ]
        )

        capability_card(
            "3.",
            "Semantic Views & Cortex Analyst",
            [
                "Create semantic views that map business concepts to tables",
                "Add dimensions, metrics, synonyms, verified queries",
                "Enable natural-language-to-SQL for business users",
                "Audit and debug existing semantic views",
                '"What was MRR last quarter?" -> correct SQL + results',
            ]
        )

    with col2:
        capability_card(
            "4.",
            "Cortex Agents (AI Agents)",
            [
                "Build agents that route between Analyst + Search tools",
                "Create evaluation datasets and benchmark accuracy",
                "Iterate from 65% -> 96% accuracy over optimization cycles",
                "Deploy to Snowflake Intelligence for org-wide self-service",
                "Debug production failures using request IDs",
            ]
        )

        capability_card(
            "5.",
            "Streamlit Apps",
            [
                "Generate data apps, dashboards, and forms",
                "Deploy directly to Snowflake (stages + Streamlit in Snowflake)",
                "FinOps dashboards, customer preference forms, analytics UIs",
                "Mechanical Rock built and deployed a working app in minutes",
            ]
        )

        capability_card(
            "6.",
            "Account Admin & FinOps",
            [
                "Find tables with PII, audit privileges, show role hierarchies",
                '"Which 5 service types use the most credits?"',
                "Identify and clean up unused databases, warehouses, roles",
                "Mechanical Rock automated full account cleanup via CoCo",
                "Query optimization: explain + fix slow queries",
            ]
        )

    st.markdown("---")

    st.markdown("### Real-World Example: Zero to Data Platform")

    st.markdown(f"""
    <div class="section-card">
        <div style="color: {SNOWFLAKE_WHITE} !important; font-weight: 700; margin-bottom: 0.75rem;">
            Slalom Order Management Platform (built entirely with CoCo CLI prompts)
        </div>
        <p><strong>Prompt 1:</strong> "Create a repo with S3 storage integration and Snowpipe ingestion for Customers, Orders, Products, and Events."</p>
        <p><strong>Prompt 2:</strong> "Add RAW and CONFORMED schemas with hygiene, integrity, and normalization."</p>
        <p><strong>Prompt 3:</strong> "Transform into a CONSUMPTION schema with denormalized reporting views."</p>
        <p><strong>Prompt 4:</strong> "Create a semantic view and deploy a Cortex Agent for Snowflake Intelligence."</p>
        <p style="color: {ACCENT_GREEN} !important; font-weight: 600; margin-top: 0.75rem;">Result: Complete data platform from ingestion to AI-powered natural language queries -- in days, not weeks.</p>
    </div>
    """, unsafe_allow_html=True)

    screenshot_placeholder(
        "Diagram: Prompt -> RAW -> CONFORMED -> CONSUMPTION -> Semantic View -> Agent",
        "Before the session -- create or use Slalom's diagram"
    )


elif nav == "4. Prerequisites":
    hero_banner("Prerequisites", "What you need before the session starts")

    st.markdown("### For Everyone (Required)")

    st.markdown("""
    - Browser access to **Snowsight** in the shared demo account
    - Cortex Code enabled (you can see the CoCo icon in the bottom-right)
    - Required roles granted:
      - `SNOWFLAKE.COPILOT_USER`
      - `SNOWFLAKE.CORTEX_USER` or `SNOWFLAKE.CORTEX_AGENT_USER`
    - Cross-region inference enabled for Cortex models
    """)

    success("This lab can be completed <strong>100% in Snowsight</strong>. No terminal or CLI needed.")

    st.markdown("---")

    st.markdown("### For SE Coaches (Optional -- CLI)")

    st.markdown("**CoCo CLI install:**")
    st.code("""curl -LsS https://ai.snowflake.com/static/cc-scripts/install.sh | sh
cortex --version""", language="bash")

    st.markdown("**CoCo Desktop:** Download the `.dmg` from the internal release folder. Drag to `/Applications`.")

    st.markdown("---")

    st.markdown("### Account Setup (Admin -- before the session)")

    st.code("""-- Enable cross-region inference
ALTER ACCOUNT SET CORTEX_ENABLED_CROSS_REGION = 'AWS_US';

-- Grant required roles to participants
GRANT DATABASE ROLE SNOWFLAKE.COPILOT_USER TO ROLE <participant_role>;
GRANT DATABASE ROLE SNOWFLAKE.CORTEX_USER TO ROLE <participant_role>;

-- Ensure ATOM_HACKATHON database exists with sample data
USE DATABASE ATOM_HACKATHON;
SHOW TABLES;""", language="sql")


elif nav == "5. Setup & Sanity Check":
    hero_banner("Environment Setup", "Get connected and verify everything works")

    step_header("1", "Log into Snowsight")
    st.markdown("Open Snowsight and switch to the shared demo account.")

    step_header("2", "Open Cortex Code")
    st.markdown("Click the **Cortex Code icon** in the bottom-right corner of Snowsight.")

    screenshot_placeholder(
        "Cortex Code icon location in Snowsight (bottom-right corner)",
        "During setup"
    )

    step_header("3", "Run the Sanity Prompt")
    st.markdown("Paste this into the CoCo panel:")

    prompt_block("Sanity Check",
        "Sanity check: tell me which database and schema I'm currently connected to, "
        "what role I'm using, and whether you can see an ATOM_HACKATHON database."
    )

    step_header("4", "Verify the Response")
    st.markdown("You should see your **database**, **schema**, and **role** confirmed.")

    screenshot_placeholder(
        "Successful sanity-check response showing database, schema, and role",
        "During setup"
    )

    st.markdown("---")

    st.markdown("### Troubleshooting")

    with st.expander("Can't see the CoCo icon?"):
        st.markdown("Your account may have Copilot disabled. Contact your account admin.")

    with st.expander('"Model not available" error?'):
        st.markdown("Cross-region inference needs to be enabled:")
        st.code("ALTER ACCOUNT SET CORTEX_ENABLED_CROSS_REGION = 'AWS_US';", language="sql")

    with st.expander('"Permission denied"?'):
        st.markdown("Ask admin to grant:")
        st.code("""GRANT DATABASE ROLE SNOWFLAKE.COPILOT_USER TO ROLE <your_role>;
GRANT DATABASE ROLE SNOWFLAKE.CORTEX_USER TO ROLE <your_role>;""", language="sql")

    with st.expander("Slow responses?"):
        st.markdown("Try switching to a different model in CoCo settings. Claude Sonnet 4.0 is faster than Opus.")

    with st.expander("Still stuck?"):
        warning("Pair up with someone who has it working. Don't debug in front of the room.")


elif nav == "6. Prompting Guide":
    hero_banner("Prompting Guide", "RICCE pattern + 5 tips for getting the best results")

    st.markdown("### The RICCE Prompt Pattern")

    callout(
        "Use this structure every time you prompt CoCo. "
        "It works for both technical and non-technical users."
    )

    st.markdown("""
    | Letter | Stands For | Example |
    |---|---|---|
    | **R** | Role | "You are my pipeline analyst." |
    | **I** | Input | "Use tables in the ATOM_HACKATHON database." |
    | **C** | Context | "I'm an AE with ~20 enterprise accounts; every Monday I review my pipeline." |
    | **C** | Constraints | "Keep it to 5 bullets, no SQL yet." |
    | **E** | End state | "Give me a checklist I can follow every Monday." |
    """)

    st.markdown("**Combined example:**")
    prompt_block("RICCE Example",
        "You are my pipeline analyst. I'm an AE with ~20 enterprise accounts.<br>"
        "Using tables in the ATOM_HACKATHON database, propose a 5-step checklist<br>"
        "for my Monday pipeline review. Keep the answer under 15 bullet points<br>"
        "and avoid SQL for now. End with one example question per step that I can<br>"
        "ask you next time."
    )

    st.markdown("---")

    st.markdown("### 5 Prompting Tips")

    tips = [
        ("Start with natural language", "Only ask for SQL when you need it. CoCo translates your intent into queries and explains them back."),
        ("Tell it your role and objective", '"I\'m an AE for UK retail accounts..." beats "help me with data". Context drives better results.'),
        ("Ask for small steps", '"First summarise tables; then write one query; then improve it." Mirrors CoCo\'s planned, multi-step behavior.'),
        ("Let it explain errors", 'If a query fails, paste the error and say: "Explain this error in plain English and fix the query."'),
        ("End with 'make this reusable'", "Ask for comments, naming conventions, and a 'how to rerun' note. Turn outputs into team assets."),
    ]

    for i, (title, desc) in enumerate(tips, 1):
        st.markdown(f"""
        <div class="section-card">
            <div style="display: flex; align-items: flex-start; gap: 1rem;">
                <span class="step-number">{i}</span>
                <div>
                    <div style="color: {SNOWFLAKE_WHITE} !important; font-weight: 600; margin-bottom: 0.3rem;">{title}</div>
                    <p style="margin: 0;">{desc}</p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)


elif nav == "7. Exercises":
    hero_banner("Hands-On Exercises", "Three tiers of ambition -- pick your level")

    st.markdown("""
    Choose the exercise that matches your comfort level. AE/SE pairs should aim for at least
    **Exercise A** together, then stretch to **B** or **C** if time allows.
    """)

    st.markdown(f"""
    <div style="display: flex; gap: 1rem; margin-bottom: 1.5rem; flex-wrap: wrap;">
        <div>{tier_badge('starter')}<span style="color: #CBD5E1 !important;"> Everyone &mdash; 5 min</span></div>
        <div>{tier_badge('builder')}<span style="color: #CBD5E1 !important;"> AE/SE pairs &mdash; 15 min</span></div>
        <div>{tier_badge('poc')}<span style="color: #CBD5E1 !important;"> SE-led teams &mdash; 20 min</span></div>
    </div>
    """, unsafe_allow_html=True)

    tab_a, tab_b, tab_c = st.tabs(["A: Explore & Query", "B: Semantic View", "C: Build a POC"])

    with tab_a:
        st.markdown(f"{tier_badge('starter')}", unsafe_allow_html=True)
        st.markdown("### Exercise A: Explore & Query (5 min)")
        st.markdown("Discover what's in the shared database and write your first query with CoCo.")

        step_header("1", "Discover Tables")
        prompt_block("Step A1 -- Discover",
            "Show me all the tables in the ATOM_HACKATHON database. For each table, tell me:<br>"
            "1. How many rows it has<br>"
            "2. What it contains (in one sentence)<br>"
            "3. One interesting question I could answer with it"
        )

        screenshot_placeholder("CoCo listing tables with descriptions and suggested questions", "During Exercise A")

        step_header("2", "Write a Query")
        st.markdown("Pick one of the suggested questions and ask CoCo to write SQL for it:")
        prompt_block("Step A2 -- Query",
            "Write a SQL query that answers: '[your chosen question]'<br><br>"
            "Requirements:<br>"
            "- Use the ATOM_HACKATHON database<br>"
            "- Comment each section so a non-technical person can follow<br>"
            "- Keep it under 20 lines"
        )

        step_header("3", "Run and Explore")
        st.markdown("Run the query in Snowsight. If it fails, paste the error into CoCo:")
        prompt_block("Fix Errors",
            "Explain this error in plain English and fix the query."
        )

        screenshot_placeholder("Query results grid in Snowsight", "During Exercise A")

        success("You just used CoCo to explore data and write your first query. That's the foundation for everything else.")

    with tab_b:
        st.markdown(f"{tier_badge('builder')}", unsafe_allow_html=True)
        st.markdown("### Exercise B: Build a Semantic View (15 min)")
        st.markdown("""
        A **semantic view** maps business concepts (like "revenue" or "account name") to physical
        tables and columns. Once created, anyone can ask natural-language questions and get correct SQL back.
        """)

        callout("This is the most common first step for customer POCs. A semantic view unlocks Cortex Analyst and Cortex Agents.")

        step_header("1", "Create the Semantic View")
        prompt_block("Step B1 -- Create",
            "Using the semantic-view skill, create a semantic view from the tables in<br>"
            "ATOM_HACKATHON.PUBLIC. Call it SALES_ANALYTICS so our sales team can ask<br>"
            "natural-language questions about pipeline, accounts, and activity.<br><br>"
            "Include dimensions for account names, regions, and owners.<br>"
            "Include metrics for deal amounts, close rates, and activity counts."
        )

        st.markdown("CoCo will analyze your tables, propose dimensions/metrics, and ask for confirmation before creating.")

        screenshot_placeholder("CoCo proposing semantic view structure with dimensions and metrics", "During Exercise B")

        step_header("2", "Test with Business Questions")
        prompt_block("Step B2 -- Test",
            "Test my SALES_ANALYTICS semantic view with these questions:<br>"
            "- 'What are our top 10 accounts by deal value?'<br>"
            "- 'Which region has the highest close rate?'<br>"
            "- 'Show me accounts with no activity in the last 30 days'"
        )

        step_header("3", "Audit and Improve")
        prompt_block("Step B3 -- Audit",
            "Audit my semantic view ATOM_HACKATHON.PUBLIC.SALES_ANALYTICS for best practices.<br>"
            "Check if verified queries work correctly and identify missing descriptions or synonyms."
        )

        screenshot_placeholder("CoCo audit results showing pass/fail and improvement suggestions", "During Exercise B")

        success(
            "You just built a semantic view that lets anyone on the team ask business questions in plain English. "
            "This is the foundation for Cortex Agents and Snowflake Intelligence."
        )

    with tab_c:
        st.markdown(f"{tier_badge('poc')}", unsafe_allow_html=True)
        st.markdown("### Exercise C: Build a POC (20 min)")
        st.markdown("Choose **one** of these paths and build something demo-able:")

        st.markdown("---")

        st.markdown(f"#### Option 1: Cortex Agent")
        st.markdown("Build an AI agent that answers business questions using your semantic view.")
        prompt_block("Option 1 -- Agent",
            "Using the cortex-agent skill, create a Cortex Agent called SALES_ASSISTANT<br>"
            "that uses my semantic view SALES_ANALYTICS. This agent will help our sales<br>"
            "team analyze pipeline, understand accounts, and track activity.<br><br>"
            "Test it with: 'What are the top deals at risk this quarter?'"
        )

        st.markdown("---")

        st.markdown(f"#### Option 2: Streamlit App")
        st.markdown("Build a data app or dashboard on the hackathon data.")
        prompt_block("Option 2 -- Streamlit",
            "Build a Streamlit app that shows a dashboard for ATOM_HACKATHON data.<br>"
            "Include:<br>"
            "- A summary of total pipeline value and deal count<br>"
            "- A bar chart of deals by region<br>"
            "- A table of the top 10 accounts by value<br>"
            "- A text input where I can filter by account name"
        )

        st.markdown("---")

        st.markdown(f"#### Option 3: Pipeline Automation")
        st.markdown("Build a dbt project or Dynamic Table pipeline.")
        prompt_block("Option 3 -- Pipeline",
            "Create a dbt project for the ATOM_HACKATHON database.<br>"
            "Include:<br>"
            "- A staging model that cleans the raw data<br>"
            "- A mart model that creates an analytics-ready view<br>"
            "- Basic tests (not_null, unique) for key columns<br>"
            "- Run the models and show me the results"
        )

        st.markdown("---")

        st.markdown(f"#### Option 4: Account Admin / FinOps")
        st.markdown("Use CoCo for Snowflake account operations.")
        prompt_block("Option 4 -- Admin",
            "Help me understand my Snowflake account:<br>"
            "1. Which 5 service types are using the most credits?<br>"
            "2. What was the most expensive warehouse in the last 30 days?<br>"
            "3. Are there any databases not accessed in 90 days?<br>"
            "4. Do any tables have PII that should be tagged?"
        )

        purple_box(
            "Whatever you build here becomes your <strong>hackathon project seed</strong>. "
            "You'll pitch it in the Brainstorm Session at 14:50 and build it out during the Build Sprint."
        )


elif nav == "8. Extensibility":
    hero_banner("Extensibility", "Skills, AGENTS.md, and MCP")

    st.markdown("### Three Ways to Customize CoCo")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="section-card">
            <div style="color: {SNOWFLAKE_BLUE} !important; font-weight: 700; margin-bottom: 0.5rem;">Skills</div>
            <p>Reusable playbooks encoded as <code>SKILL.md</code> files. CoCo invokes them automatically based on your prompt.</p>
            <p style="font-size: 0.85rem;"><strong>Examples:</strong> create-semantic-view, optimize-agent, audit-account, dbt-performance</p>
            <p style="font-size: 0.85rem;"><strong>Impact:</strong> Snowflake's Product Data Science team used a dbt skill to cut model runtime from ~10 hours to under 2 hours</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="section-card">
            <div style="color: {ACCENT_GREEN} !important; font-weight: 700; margin-bottom: 0.5rem;">AGENTS.md</div>
            <p>Persistent instructions that live in your repo. CoCo reads them at the start of every session.</p>
            <p style="font-size: 0.85rem;"><strong>Use for:</strong> naming conventions, project rules, deployment targets, team preferences</p>
            <p style="font-size: 0.85rem;"><strong>Open format:</strong> Works with Claude Code and other coding agents too</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="section-card">
            <div style="color: {ACCENT_PURPLE} !important; font-weight: 700; margin-bottom: 0.5rem;">MCP (Model Context Protocol)</div>
            <p>Connect CoCo to external systems via standardized interfaces.</p>
            <p style="font-size: 0.85rem;"><strong>Integrations:</strong> Jira, GitHub, Slack, documentation systems, issue trackers</p>
            <p style="font-size: 0.85rem;"><strong>Use case:</strong> CoCo can read Jira tickets and create Snowflake objects to match requirements</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### How Skills Work")
    st.markdown("""
    1. Someone identifies a useful recurring workflow (like the one you just built)
    2. They write a `SKILL.md` file describing the workflow step-by-step
    3. The skill gets added to a team repo or CoCo's skill registry
    4. Next time, anyone triggers it with a short prompt instead of re-describing everything
    """)

    callout(
        "You don't need to create skills today. Just know that any useful workflow you build "
        "in the hackathon <strong>can become a shared skill</strong> for the whole team."
    )


elif nav == "9. Wrap-Up & Resources":
    hero_banner("Wrap-Up", "What you did, what's next, and where to learn more")

    st.markdown("### What You Learned")
    st.markdown("""
    - **What CoCo is:** Snowflake's AI coding agent -- Snowsight + CLI
    - **What it can build:** SQL, pipelines, semantic views, agents, Streamlit apps, admin workflows
    - **How to prompt it:** RICCE pattern, small steps, explain-and-fix, make-it-reusable
    - **Hands-on experience:** You explored data, wrote queries, and (optionally) built a semantic view or POC
    """)

    st.markdown("---")

    st.markdown("### What's Next (Hackathon Agenda)")
    st.markdown("""
    | Time | Block |
    |---|---|
    | **14:50** | Brainstorm Session -- pitch your POC idea to the team |
    | **15:30** | Build Sprint -- build your POC with CoCo (90 min) |
    | **17:00** | Demo Showcase -- show the problem, what CoCo does, and why it matters |
    """)

    callout(
        "Your exercise output is your <strong>hackathon project seed</strong>. Extend it, combine it with a teammate's idea, "
        "or pivot to something new during the brainstorm."
    )

    st.markdown("---")

    st.markdown("### POC Ideas for the Build Sprint")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        **For AE-led teams:**
        - Meeting prep assistant (pulls account data, proposes agenda)
        - Pipeline health dashboard (Streamlit app)
        - Account risk scorer using semantic views
        - Weekly forecast checker with natural language
        """)
    with col2:
        st.markdown("""
        **For SE-led teams:**
        - Full Cortex Agent on customer data (Analyst + Search)
        - dbt pipeline from raw to consumption layer
        - FinOps dashboard with cost anomaly detection
        - Semantic view + Agent deployed to Snowflake Intelligence
        """)

    st.markdown("---")

    st.markdown("### Resources")

    st.markdown("""
    | Resource | Link |
    |---|---|
    | Cortex Code Docs | [docs.snowflake.com/.../cortex-code](https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code) |
    | CoCo in Snowsight | [docs.snowflake.com/.../cortex-code-snowsight](https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code-snowsight) |
    | CoCo CLI Docs | [docs.snowflake.com/.../cortex-code-cli](https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code-cli) |
    | Semantic Views Guide | [docs.snowflake.com/.../views-semantic](https://docs.snowflake.com/en/user-guide/views-semantic/overview) |
    | Cortex Agents Guide | [docs.snowflake.com/.../cortex-agents](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents) |
    | Blog: Semantic Views + Agents with CoCo | [medium.com/snowflake](https://medium.com/snowflake/mastering-semantic-views-and-cortex-agents-with-cortex-code-ba97afcc5aa9) |
    | Blog: End-to-End Pipeline with CoCo | [medium.com/slalom-blog](https://medium.com/slalom-blog/cortex-code-snowflakes-ai-coding-agent-for-modern-data-teams-fdc0619a8d40) |
    | Slack | `#feat-cortex-code-cli` |
    """)


elif nav == "Export Markdown":
    hero_banner("Export", "Download the full lab as Markdown")

    st.markdown("Click below to download the complete lab page as a `.md` file you can paste into Confluence, Jira, or Notion.")

    st.download_button(
        label="Download Lab as Markdown",
        data=FULL_MARKDOWN,
        file_name="team_atom_coco_hackathon_lab.md",
        mime="text/markdown",
        type="primary",
    )

    st.markdown("---")

    with st.expander("Preview Markdown"):
        st.markdown(FULL_MARKDOWN)
