import streamlit as st


st.set_page_config(
    page_title="Inkrilo — AI Email Assistant",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        :root {
            --ink: #182033;
            --muted: #687386;
            --line: #e5e8ee;
            --surface: #f7f8fb;
            --accent: #5b5bd6;
            --accent-dark: #4747bd;
        }

        [data-testid="stHeader"],
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        [data-testid="stStatusWidget"],
        #MainMenu,
        footer {
            display: none !important;
        }

        .stApp {
            color: var(--ink);
            background:
                radial-gradient(circle at 92% 0%, rgba(91, 91, 214, 0.09), transparent 25rem),
                #ffffff;
        }

        .block-container {
            max-width: 1240px;
            padding-top: 2.4rem;
            padding-bottom: 3rem;
        }

        .topbar {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 4.5rem;
            position: relative;
            z-index: 2;
        }

        .brand {
            display: flex;
            align-items: center;
            gap: 0.7rem;
        }

        .brand-mark {
            display: grid;
            place-items: center;
            width: 2.4rem;
            height: 2.4rem;
            color: white;
            background: linear-gradient(135deg, #7272e8, #4747bd);
            border-radius: 0.75rem;
            box-shadow: 0 8px 20px rgba(71, 71, 189, 0.2);
            font-size: 1.05rem;
        }

        .brand-name {
            color: var(--ink);
            font-size: 1.05rem;
            font-weight: 780;
            letter-spacing: -0.02em;
        }

        .brand-tag {
            color: var(--muted);
            font-size: 0.78rem;
        }

        .status {
            display: inline-flex;
            align-items: center;
            gap: 0.45rem;
            color: var(--muted);
            background: #f8f9fb;
            border: 1px solid var(--line);
            border-radius: 999px;
            font-size: 0.76rem;
            font-weight: 650;
            padding: 0.42rem 0.72rem;
        }

        .status-dot {
            width: 0.45rem;
            height: 0.45rem;
            background: #a0a8b5;
            border-radius: 50%;
        }

        .eyebrow {
            color: var(--accent);
            font-size: 0.75rem;
            font-weight: 750;
            letter-spacing: 0.12em;
            margin-bottom: 0.55rem;
            text-transform: uppercase;
        }

        .hero-title {
            color: var(--ink);
            font-size: clamp(2.3rem, 5vw, 4.1rem);
            font-weight: 790;
            letter-spacing: -0.055em;
            line-height: 1;
            margin: 0;
            max-width: 780px;
        }

        .hero-copy {
            color: var(--muted);
            font-size: 1rem;
            line-height: 1.65;
            margin: 1rem 0 2.4rem;
            max-width: 610px;
        }

        .section-title {
            color: var(--ink);
            font-size: 1.05rem;
            font-weight: 730;
            margin-bottom: 0.2rem;
        }

        .section-copy {
            color: var(--muted);
            font-size: 0.85rem;
            margin-bottom: 1rem;
        }

        .result-empty {
            min-height: 25.35rem;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            background: var(--surface);
            border: 1px dashed #ccd2dc;
            border-radius: 0.9rem;
            padding: 2rem;
        }

        .result-icon {
            display: grid;
            place-items: center;
            width: 3rem;
            height: 3rem;
            color: var(--accent);
            background: #ececfc;
            border-radius: 0.9rem;
            font-size: 1.2rem;
            margin-bottom: 1rem;
        }

        .result-title {
            color: var(--ink);
            font-size: 1rem;
            font-weight: 720;
            margin-bottom: 0.35rem;
        }

        .result-copy {
            color: var(--muted);
            font-size: 0.85rem;
            line-height: 1.55;
            max-width: 22rem;
        }

        .privacy {
            color: #596579;
            font-size: 0.76rem;
            margin-top: 0.8rem;
        }

        div[data-testid="stTextArea"] textarea {
            color: var(--ink) !important;
            background: #ffffff !important;
            border-color: #dfe3e9;
            border-radius: 0.7rem;
            caret-color: var(--ink);
            -webkit-text-fill-color: var(--ink);
            opacity: 1;
        }

        div[data-testid="stTextArea"] textarea::placeholder {
            color: #778295 !important;
            -webkit-text-fill-color: #778295;
            opacity: 1;
        }

        div[data-testid="stTextArea"] textarea:focus {
            border-color: var(--accent);
            box-shadow: 0 0 0 1px var(--accent);
        }

        div[data-testid="stForm"] {
            background: transparent;
            border: 0;
        }

        div[data-testid="stAlert"] {
            color: var(--ink);
        }

        div[data-testid="stAlert"] p {
            color: inherit !important;
        }

        div[data-testid="stFormSubmitButton"] button[kind="primary"] {
            color: #ffffff !important;
            background: var(--accent);
            border-color: var(--accent);
            border-radius: 0.7rem;
            font-weight: 700;
            min-height: 2.8rem;
        }

        div[data-testid="stFormSubmitButton"] button[kind="primary"]:hover {
            background: var(--accent-dark);
            border-color: var(--accent-dark);
        }

        @media (max-width: 768px) {
            .block-container {
                padding-top: 1.5rem;
            }

            .topbar {
                margin-bottom: 3rem;
            }

            .brand-tag,
            .status {
                display: none;
            }

            .hero-title {
                font-size: 2.55rem;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)


st.markdown(
    """
    <div class="topbar">
        <div class="brand">
            <div class="brand-mark">✦</div>
            <div>
                <div class="brand-name">Inkrilo</div>
                <div class="brand-tag">AI Email Assistant</div>
            </div>
        </div>
        <div class="status">
            <span class="status-dot"></span>
            AI connection pending
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="eyebrow">Simple email assistance</div>', unsafe_allow_html=True)
st.markdown(
    '<h1 class="hero-title">Turn any email into<br>a clear reply.</h1>',
    unsafe_allow_html=True,
)
st.markdown(
    """
    <p class="hero-copy">
        Paste the email, briefly say what you want to communicate, and get a
        ready-to-send draft.
    </p>
    """,
    unsafe_allow_html=True,
)


input_column, output_column = st.columns([1.05, 0.95], gap="large")

with input_column:
    st.markdown('<div class="section-title">Email</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-copy">Paste the message you want to answer.</div>',
        unsafe_allow_html=True,
    )

    with st.form("reply_form", clear_on_submit=False):
        email_content = st.text_area(
            "Email content",
            placeholder="Paste the received email here...",
            height=250,
            label_visibility="collapsed",
        )
        reply_context = st.text_area(
            "Reply context",
            placeholder="What should your reply say? (optional)",
            height=110,
            label_visibility="collapsed",
        )
        generate_reply = st.form_submit_button(
            "✦  Generate reply",
            type="primary",
            use_container_width=True,
        )

    st.markdown(
        '<div class="privacy">🔒 Avoid entering passwords or sensitive personal information.</div>',
        unsafe_allow_html=True,
    )

with output_column:
    st.markdown('<div class="section-title">Your reply</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-copy">The generated draft will appear here.</div>',
        unsafe_allow_html=True,
    )

    if generate_reply:
        if not email_content.strip():
            st.warning("Paste an email before generating a reply.")
        else:
            st.info(
                "The interface is ready. Gemini integration will generate the "
                "reply in this panel."
            )
    else:
        st.markdown(
            """
            <div class="result-empty">
                <div class="result-icon">✦</div>
                <div class="result-title">Your draft will appear here</div>
                <div class="result-copy">
                    Add an email on the left and click “Generate reply”.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
