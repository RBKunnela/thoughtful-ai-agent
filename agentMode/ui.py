"""
ARMOUR AgentMode - Clara Premium UI Design
Beautiful, accessible UI with dark/light themes following WCAG 2.1 AA.
"""

import gradio as gr
from typing import Optional

from agent import ARIAAgent
from config import config


def get_premium_css() -> str:
    """Generate Clara Premium CSS with dark/light theme support."""
    return """
    /* ============================================
       CLARA PREMIUM DESIGN SYSTEM
       WCAG 2.1 AA Compliant | Dark/Light Themes
    ============================================ */

    :root {
        /* Light Theme (Default) */
        --bg-primary: #f8fafc;
        --bg-secondary: #ffffff;
        --bg-tertiary: #f1f5f9;
        --bg-glass: rgba(255, 255, 255, 0.8);
        --bg-glass-hover: rgba(255, 255, 255, 0.95);

        --text-primary: #0f172a;
        --text-secondary: #475569;
        --text-muted: #64748b;
        --text-inverse: #ffffff;

        --accent-primary: #6366f1;
        --accent-secondary: #8b5cf6;
        --accent-gradient: linear-gradient(135deg, #6366f1 0%, #8b5cf6 50%, #a855f7 100%);
        --accent-glow: rgba(99, 102, 241, 0.25);

        --success: #10b981;
        --warning: #f59e0b;
        --error: #ef4444;

        --border-light: rgba(0, 0, 0, 0.08);
        --border-medium: rgba(0, 0, 0, 0.12);

        --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.05);
        --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -2px rgba(0, 0, 0, 0.1);
        --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -4px rgba(0, 0, 0, 0.1);
        --shadow-glow: 0 0 40px var(--accent-glow);

        --radius-sm: 8px;
        --radius-md: 12px;
        --radius-lg: 16px;
        --radius-xl: 24px;

        --transition-fast: 150ms cubic-bezier(0.4, 0, 0.2, 1);
        --transition-normal: 250ms cubic-bezier(0.4, 0, 0.2, 1);
        --transition-slow: 350ms cubic-bezier(0.4, 0, 0.2, 1);
    }

    /* Dark Theme */
    .dark-theme {
        --bg-primary: #0a0a0f;
        --bg-secondary: #12121a;
        --bg-tertiary: #1a1a24;
        --bg-glass: rgba(18, 18, 26, 0.85);
        --bg-glass-hover: rgba(26, 26, 36, 0.95);

        --text-primary: #f8fafc;
        --text-secondary: #cbd5e1;
        --text-muted: #94a3b8;
        --text-inverse: #0f172a;

        --border-light: rgba(255, 255, 255, 0.06);
        --border-medium: rgba(255, 255, 255, 0.1);

        --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.3);
        --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.4), 0 2px 4px -2px rgba(0, 0, 0, 0.3);
        --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.5), 0 4px 6px -4px rgba(0, 0, 0, 0.4);
    }

    /* ============================================
       BASE STYLES
    ============================================ */

    * {
        box-sizing: border-box;
    }

    .gradio-container {
        background: var(--bg-primary) !important;
        font-family: 'Inter', 'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
        min-height: 100vh !important;
        transition: background var(--transition-normal) !important;
    }

    /* Dark theme background with subtle gradient */
    .dark-theme .gradio-container {
        background: linear-gradient(180deg, var(--bg-primary) 0%, #0d0d14 100%) !important;
    }

    /* Light theme background */
    .light-theme .gradio-container {
        background: linear-gradient(180deg, var(--bg-primary) 0%, #e2e8f0 100%) !important;
    }

    /* ============================================
       HEADER
    ============================================ */

    .premium-header {
        background: var(--bg-glass) !important;
        backdrop-filter: blur(20px) saturate(180%) !important;
        -webkit-backdrop-filter: blur(20px) saturate(180%) !important;
        border: 1px solid var(--border-light) !important;
        border-radius: var(--radius-xl) !important;
        padding: 32px 40px !important;
        margin-bottom: 24px !important;
        box-shadow: var(--shadow-lg), var(--shadow-glow) !important;
        position: relative !important;
        overflow: hidden !important;
    }

    .premium-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: var(--accent-gradient);
    }

    .premium-header h1 {
        font-size: 2.5rem !important;
        font-weight: 800 !important;
        letter-spacing: -0.02em !important;
        margin: 0 0 8px 0 !important;
        background: var(--accent-gradient) !important;
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        background-clip: text !important;
    }

    .premium-header p {
        color: var(--text-secondary) !important;
        font-size: 1rem !important;
        margin: 0 !important;
        font-weight: 500 !important;
    }

    .premium-header .badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: var(--accent-primary);
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-top: 12px;
    }

    /* ============================================
       CHAT CONTAINER
    ============================================ */

    .chat-wrapper {
        background: var(--bg-glass) !important;
        backdrop-filter: blur(20px) saturate(180%) !important;
        -webkit-backdrop-filter: blur(20px) saturate(180%) !important;
        border: 1px solid var(--border-light) !important;
        border-radius: var(--radius-xl) !important;
        padding: 24px !important;
        box-shadow: var(--shadow-lg) !important;
        transition: all var(--transition-normal) !important;
    }

    .chat-wrapper:hover {
        box-shadow: var(--shadow-lg), var(--shadow-glow) !important;
    }

    /* Chatbot styling */
    .chatbot-container {
        background: var(--bg-tertiary) !important;
        border-radius: var(--radius-lg) !important;
        border: 1px solid var(--border-light) !important;
        min-height: 500px !important;
    }

    /* Message bubbles - User */
    .message-wrap .message.user {
        background: var(--accent-gradient) !important;
        color: var(--text-inverse) !important;
        border-radius: var(--radius-lg) var(--radius-lg) 4px var(--radius-lg) !important;
        padding: 16px 20px !important;
        max-width: 75% !important;
        margin-left: auto !important;
        box-shadow: var(--shadow-md), 0 0 20px var(--accent-glow) !important;
        font-weight: 500 !important;
        line-height: 1.6 !important;
    }

    /* Message bubbles - Bot */
    .message-wrap .message.bot {
        background: var(--bg-secondary) !important;
        color: var(--text-primary) !important;
        border: 1px solid var(--border-light) !important;
        border-radius: var(--radius-lg) var(--radius-lg) var(--radius-lg) 4px !important;
        padding: 16px 20px !important;
        max-width: 80% !important;
        box-shadow: var(--shadow-sm) !important;
        line-height: 1.7 !important;
    }

    .message-wrap .message.bot strong {
        color: var(--accent-primary) !important;
    }

    /* ============================================
       INPUT AREA
    ============================================ */

    .input-row {
        margin-top: 20px !important;
    }

    .premium-input {
        background: var(--bg-secondary) !important;
        border: 2px solid var(--border-light) !important;
        border-radius: var(--radius-lg) !important;
        padding: 16px 20px !important;
        font-size: 1rem !important;
        color: var(--text-primary) !important;
        transition: all var(--transition-fast) !important;
        box-shadow: var(--shadow-sm) !important;
    }

    .premium-input:focus {
        border-color: var(--accent-primary) !important;
        box-shadow: 0 0 0 4px var(--accent-glow), var(--shadow-md) !important;
        outline: none !important;
    }

    .premium-input::placeholder {
        color: var(--text-muted) !important;
    }

    textarea, input[type="text"] {
        background: var(--bg-secondary) !important;
        color: var(--text-primary) !important;
        border: 2px solid var(--border-light) !important;
        border-radius: var(--radius-md) !important;
        transition: all var(--transition-fast) !important;
    }

    textarea:focus, input[type="text"]:focus {
        border-color: var(--accent-primary) !important;
        box-shadow: 0 0 0 4px var(--accent-glow) !important;
        outline: none !important;
    }

    /* ============================================
       BUTTONS
    ============================================ */

    .btn-primary {
        background: var(--accent-gradient) !important;
        color: white !important;
        border: none !important;
        border-radius: var(--radius-md) !important;
        padding: 14px 28px !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        cursor: pointer !important;
        transition: all var(--transition-fast) !important;
        box-shadow: var(--shadow-md), 0 0 20px var(--accent-glow) !important;
        position: relative !important;
        overflow: hidden !important;
    }

    .btn-primary::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
        transition: left 0.5s;
    }

    .btn-primary:hover {
        transform: translateY(-2px) !important;
        box-shadow: var(--shadow-lg), 0 0 30px var(--accent-glow) !important;
    }

    .btn-primary:hover::before {
        left: 100%;
    }

    .btn-primary:active {
        transform: translateY(0) !important;
    }

    .btn-secondary {
        background: var(--bg-secondary) !important;
        color: var(--text-primary) !important;
        border: 1px solid var(--border-medium) !important;
        border-radius: var(--radius-md) !important;
        padding: 12px 20px !important;
        font-weight: 500 !important;
        cursor: pointer !important;
        transition: all var(--transition-fast) !important;
    }

    .btn-secondary:hover {
        background: var(--bg-tertiary) !important;
        border-color: var(--accent-primary) !important;
        color: var(--accent-primary) !important;
    }

    .btn-icon {
        background: var(--bg-glass) !important;
        border: 1px solid var(--border-light) !important;
        border-radius: var(--radius-sm) !important;
        padding: 10px !important;
        cursor: pointer !important;
        transition: all var(--transition-fast) !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
    }

    .btn-icon:hover {
        background: var(--bg-glass-hover) !important;
        border-color: var(--accent-primary) !important;
    }

    /* Theme Toggle Button */
    .theme-toggle {
        position: fixed !important;
        top: 20px !important;
        right: 20px !important;
        z-index: 1000 !important;
        background: var(--bg-glass) !important;
        backdrop-filter: blur(10px) !important;
        border: 1px solid var(--border-light) !important;
        border-radius: 50px !important;
        padding: 8px 16px !important;
        cursor: pointer !important;
        transition: all var(--transition-fast) !important;
        display: flex !important;
        align-items: center !important;
        gap: 8px !important;
        font-size: 0.85rem !important;
        font-weight: 500 !important;
        color: var(--text-secondary) !important;
    }

    .theme-toggle:hover {
        background: var(--bg-glass-hover) !important;
        border-color: var(--accent-primary) !important;
        color: var(--accent-primary) !important;
    }

    /* ============================================
       SIDEBAR
    ============================================ */

    .sidebar-panel {
        background: var(--bg-glass) !important;
        backdrop-filter: blur(20px) saturate(180%) !important;
        border: 1px solid var(--border-light) !important;
        border-radius: var(--radius-xl) !important;
        padding: 24px !important;
        box-shadow: var(--shadow-lg) !important;
    }

    .sidebar-title {
        font-size: 0.85rem !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.05em !important;
        color: var(--text-muted) !important;
        margin-bottom: 16px !important;
    }

    .quick-btn {
        background: var(--bg-secondary) !important;
        color: var(--text-primary) !important;
        border: 1px solid var(--border-light) !important;
        border-radius: var(--radius-md) !important;
        padding: 12px 16px !important;
        width: 100% !important;
        text-align: left !important;
        font-size: 0.9rem !important;
        font-weight: 500 !important;
        cursor: pointer !important;
        transition: all var(--transition-fast) !important;
        margin-bottom: 8px !important;
    }

    .quick-btn:hover {
        background: var(--accent-primary) !important;
        color: white !important;
        border-color: var(--accent-primary) !important;
        transform: translateX(4px) !important;
    }

    /* ============================================
       FEEDBACK BUTTONS
    ============================================ */

    .feedback-row {
        display: flex !important;
        gap: 12px !important;
        align-items: center !important;
        padding: 16px !important;
        background: var(--bg-tertiary) !important;
        border-radius: var(--radius-md) !important;
        margin-top: 16px !important;
    }

    .feedback-label {
        color: var(--text-secondary) !important;
        font-size: 0.9rem !important;
        font-weight: 500 !important;
    }

    .btn-feedback-positive {
        background: rgba(16, 185, 129, 0.1) !important;
        color: var(--success) !important;
        border: 1px solid rgba(16, 185, 129, 0.3) !important;
        border-radius: var(--radius-sm) !important;
        padding: 8px 20px !important;
        font-weight: 600 !important;
        cursor: pointer !important;
        transition: all var(--transition-fast) !important;
    }

    .btn-feedback-positive:hover {
        background: var(--success) !important;
        color: white !important;
    }

    .btn-feedback-negative {
        background: rgba(239, 68, 68, 0.1) !important;
        color: var(--error) !important;
        border: 1px solid rgba(239, 68, 68, 0.3) !important;
        border-radius: var(--radius-sm) !important;
        padding: 8px 20px !important;
        font-weight: 600 !important;
        cursor: pointer !important;
        transition: all var(--transition-fast) !important;
    }

    .btn-feedback-negative:hover {
        background: var(--error) !important;
        color: white !important;
    }

    /* ============================================
       ACCORDION
    ============================================ */

    .accordion {
        background: transparent !important;
        border: 1px solid var(--border-light) !important;
        border-radius: var(--radius-md) !important;
        margin-bottom: 12px !important;
        overflow: hidden !important;
    }

    .accordion-header {
        background: var(--bg-secondary) !important;
        padding: 14px 18px !important;
        font-weight: 600 !important;
        color: var(--text-primary) !important;
        cursor: pointer !important;
        transition: all var(--transition-fast) !important;
    }

    .accordion-header:hover {
        background: var(--bg-tertiary) !important;
    }

    .accordion-content {
        padding: 16px 18px !important;
        background: var(--bg-secondary) !important;
    }

    /* ============================================
       STATS DISPLAY
    ============================================ */

    .stats-grid {
        display: grid !important;
        grid-template-columns: repeat(2, 1fr) !important;
        gap: 12px !important;
    }

    .stat-card {
        background: var(--bg-tertiary) !important;
        border-radius: var(--radius-md) !important;
        padding: 16px !important;
        text-align: center !important;
    }

    .stat-value {
        font-size: 1.5rem !important;
        font-weight: 700 !important;
        color: var(--accent-primary) !important;
    }

    .stat-label {
        font-size: 0.75rem !important;
        color: var(--text-muted) !important;
        text-transform: uppercase !important;
        letter-spacing: 0.05em !important;
        margin-top: 4px !important;
    }

    /* ============================================
       ACCESSIBILITY - Focus States
    ============================================ */

    *:focus-visible {
        outline: 3px solid var(--accent-primary) !important;
        outline-offset: 2px !important;
    }

    /* Skip link for keyboard users */
    .skip-link {
        position: absolute !important;
        top: -100px !important;
        left: 50% !important;
        transform: translateX(-50%) !important;
        background: var(--accent-primary) !important;
        color: white !important;
        padding: 12px 24px !important;
        border-radius: var(--radius-md) !important;
        z-index: 10000 !important;
        transition: top 0.3s !important;
    }

    .skip-link:focus {
        top: 10px !important;
    }

    /* High contrast mode support */
    @media (prefers-contrast: high) {
        :root {
            --border-light: rgba(0, 0, 0, 0.3);
            --border-medium: rgba(0, 0, 0, 0.5);
        }

        .dark-theme {
            --border-light: rgba(255, 255, 255, 0.3);
            --border-medium: rgba(255, 255, 255, 0.5);
        }
    }

    /* Reduced motion support */
    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation-duration: 0.01ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: 0.01ms !important;
        }
    }

    /* ============================================
       ANIMATIONS
    ============================================ */

    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }

    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.6; }
    }

    @keyframes shimmer {
        0% { background-position: -200% 0; }
        100% { background-position: 200% 0; }
    }

    .animate-fade-in {
        animation: fadeIn 0.4s ease-out forwards;
    }

    .animate-pulse {
        animation: pulse 2s ease-in-out infinite;
    }

    /* ============================================
       RESPONSIVE
    ============================================ */

    @media (max-width: 768px) {
        .premium-header {
            padding: 24px !important;
        }

        .premium-header h1 {
            font-size: 1.75rem !important;
        }

        .chat-wrapper {
            padding: 16px !important;
        }

        .sidebar-panel {
            margin-top: 16px !important;
        }

        .message-wrap .message {
            max-width: 90% !important;
        }
    }

    /* ============================================
       SCROLLBAR
    ============================================ */

    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }

    ::-webkit-scrollbar-track {
        background: var(--bg-tertiary);
        border-radius: 4px;
    }

    ::-webkit-scrollbar-thumb {
        background: var(--border-medium);
        border-radius: 4px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: var(--accent-primary);
    }

    /* ============================================
       LOADING STATES
    ============================================ */

    .loading-dots {
        display: inline-flex;
        gap: 4px;
    }

    .loading-dots span {
        width: 8px;
        height: 8px;
        background: var(--accent-primary);
        border-radius: 50%;
        animation: pulse 1.4s ease-in-out infinite;
    }

    .loading-dots span:nth-child(2) { animation-delay: 0.2s; }
    .loading-dots span:nth-child(3) { animation-delay: 0.4s; }
    """


def get_theme_toggle_js() -> str:
    """JavaScript for theme toggling."""
    return """
    <script>
    (function() {
        const root = document.documentElement;
        const container = document.querySelector('.gradio-container');

        // Check for saved theme or system preference
        const savedTheme = localStorage.getItem('aria-theme');
        const systemDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
        const isDark = savedTheme ? savedTheme === 'dark' : systemDark;

        // Apply initial theme
        if (isDark) {
            container?.classList.add('dark-theme');
            container?.classList.remove('light-theme');
        } else {
            container?.classList.add('light-theme');
            container?.classList.remove('dark-theme');
        }

        // Theme toggle function
        window.toggleTheme = function() {
            const container = document.querySelector('.gradio-container');
            const isDark = container?.classList.contains('dark-theme');

            if (isDark) {
                container?.classList.remove('dark-theme');
                container?.classList.add('light-theme');
                localStorage.setItem('aria-theme', 'light');
                document.getElementById('theme-text')?.innerText = 'Dark Mode';
            } else {
                container?.classList.remove('light-theme');
                container?.classList.add('dark-theme');
                localStorage.setItem('aria-theme', 'dark');
                document.getElementById('theme-text')?.innerText = 'Light Mode';
            }
        };

        // Listen for system theme changes
        window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', e => {
            if (!localStorage.getItem('aria-theme')) {
                const container = document.querySelector('.gradio-container');
                if (e.matches) {
                    container?.classList.add('dark-theme');
                    container?.classList.remove('light-theme');
                } else {
                    container?.classList.add('light-theme');
                    container?.classList.remove('dark-theme');
                }
            }
        });
    })();
    </script>
    """


def create_chat_interface() -> gr.Blocks:
    """Create the Clara Premium chat interface with accessibility."""

    agent = ARIAAgent()

    with gr.Blocks(
        title="ARIA - Autonomous AI Agent",
        css=get_premium_css(),
        head=get_theme_toggle_js()
    ) as demo:

        # Theme state
        theme_state = gr.State(value="dark")

        # Skip link for accessibility
        gr.HTML("""
            <a href="#main-chat" class="skip-link">Skip to main content</a>
        """)

        # Theme Toggle Button
        gr.HTML("""
            <button class="theme-toggle" onclick="toggleTheme()"
                    aria-label="Toggle dark/light theme"
                    role="switch">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <circle cx="12" cy="12" r="5"/>
                    <line x1="12" y1="1" x2="12" y2="3"/>
                    <line x1="12" y1="21" x2="12" y2="23"/>
                    <line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/>
                    <line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/>
                    <line x1="1" y1="12" x2="3" y2="12"/>
                    <line x1="21" y1="12" x2="23" y2="12"/>
                    <line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/>
                    <line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/>
                </svg>
                <span id="theme-text">Light Mode</span>
            </button>
        """)

        # Header
        with gr.Column(elem_classes="premium-header"):
            gr.HTML("""
                <h1>ARIA</h1>
                <p>Autonomous Reasoning & Intelligence Agent</p>
                <div style="display: flex; gap: 8px; margin-top: 16px; flex-wrap: wrap;">
                    <span class="badge">
                        <svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor">
                            <path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"/>
                        </svg>
                        ARMOUR Framework
                    </span>
                    <span class="badge" style="background: #8b5cf6;">
                        Alma-Memory
                    </span>
                    <span class="badge" style="background: #a855f7;">
                        Veritas-Reasoning
                    </span>
                </div>
            """)

        # Main Content
        with gr.Row():
            # Chat Area (Main)
            with gr.Column(scale=3, elem_classes="chat-wrapper"):
                gr.HTML('<div id="main-chat" tabindex="-1"></div>')

                chatbot = gr.Chatbot(
                    label="Conversation",
                    height=520,
                    elem_classes="chatbot-container",
                    placeholder="Start a conversation with ARIA...",
                    layout="bubble",
                    show_label=False
                )

                # Input Row
                with gr.Row(elem_classes="input-row"):
                    msg_input = gr.Textbox(
                        placeholder="Ask about Thoughtful AI's healthcare automation agents...",
                        show_label=False,
                        scale=5,
                        container=False,
                        elem_classes="premium-input",
                        autofocus=True
                    )
                    submit_btn = gr.Button(
                        "Send",
                        variant="primary",
                        scale=1,
                        elem_classes="btn-primary"
                    )

                # Action Row
                with gr.Row():
                    clear_btn = gr.Button(
                        "Clear Chat",
                        elem_classes="btn-secondary"
                    )

                # Feedback Row
                with gr.Row(visible=False, elem_classes="feedback-row") as feedback_row:
                    gr.HTML('<span class="feedback-label">Was this helpful?</span>')
                    helpful_btn = gr.Button("Yes", elem_classes="btn-feedback-positive")
                    not_helpful_btn = gr.Button("No", elem_classes="btn-feedback-negative")

            # Sidebar
            with gr.Column(scale=1, elem_classes="sidebar-panel"):

                # Quick Questions
                gr.HTML('<div class="sidebar-title">Quick Questions</div>')
                example_btns = []
                examples = [
                    ("What does EVA do?", "Learn about eligibility verification"),
                    ("Tell me about CAM", "Discover claims processing"),
                    ("How does PHIL work?", "Explore payment posting"),
                    ("What are the benefits?", "See ROI and efficiency gains"),
                    ("Is it HIPAA compliant?", "Security and compliance info"),
                    ("How do I get started?", "Onboarding process"),
                    ("What integrations?", "EHR/PM system support")
                ]
                for text, description in examples:
                    btn = gr.Button(
                        text,
                        elem_classes="quick-btn"
                    )
                    example_btns.append((btn, text))

                gr.HTML('<div style="height: 24px;"></div>')

                # Stats Accordion
                with gr.Accordion("Session Stats", open=False, elem_classes="accordion"):
                    stats_display = gr.JSON(
                        label="",
                        value=agent.get_stats(),
                        show_label=False
                    )
                    refresh_stats_btn = gr.Button(
                        "Refresh",
                        elem_classes="btn-secondary",
                        size="sm"
                    )

                # About Accordion
                with gr.Accordion("About ARIA", open=False, elem_classes="accordion"):
                    gr.HTML(f"""
                        <div style="color: var(--text-secondary); line-height: 1.7;">
                            <p><strong>Version:</strong> {agent.version}</p>
                            <p style="margin-top: 12px;"><strong>Capabilities:</strong></p>
                            <ul style="margin: 8px 0; padding-left: 20px;">
                                <li>Contextual memory across sessions</li>
                                <li>Multi-strategy reasoning engine</li>
                                <li>Dynamic learning from feedback</li>
                                <li>Natural conversation flow</li>
                            </ul>
                            <p style="margin-top: 12px; font-size: 0.85rem; color: var(--text-muted);">
                                Powered by ARMOUR Framework
                            </p>
                        </div>
                    """)

        # Footer
        gr.HTML("""
            <div style="text-align: center; padding: 24px; color: var(--text-muted); font-size: 0.85rem;">
                <p>Built with ARMOUR Framework | WCAG 2.1 AA Accessible</p>
            </div>
        """)

        # Event Handlers
        def respond(message, history):
            _, updated = agent.respond(message, history)
            return "", updated

        def clear_chat():
            agent.reset_session()
            return [], ""

        def refresh_stats():
            return agent.get_stats()

        def provide_positive_feedback():
            agent.provide_feedback(helpful=True)
            return gr.update(visible=False)

        def provide_negative_feedback():
            agent.provide_feedback(helpful=False)
            return gr.update(visible=False)

        # Bind events
        submit_btn.click(
            respond,
            inputs=[msg_input, chatbot],
            outputs=[msg_input, chatbot]
        ).then(
            lambda: gr.update(visible=True),
            outputs=[feedback_row]
        )

        msg_input.submit(
            respond,
            inputs=[msg_input, chatbot],
            outputs=[msg_input, chatbot]
        ).then(
            lambda: gr.update(visible=True),
            outputs=[feedback_row]
        )

        clear_btn.click(
            clear_chat,
            outputs=[chatbot, msg_input]
        )

        # Example button bindings
        for btn, text in example_btns:
            btn.click(
                lambda t=text: t,
                outputs=[msg_input]
            )

        refresh_stats_btn.click(
            refresh_stats,
            outputs=[stats_display]
        )

        helpful_btn.click(
            provide_positive_feedback,
            outputs=[feedback_row]
        )

        not_helpful_btn.click(
            provide_negative_feedback,
            outputs=[feedback_row]
        )

    return demo


def launch_app(share: bool = False, server_name: str = "127.0.0.1",
               server_port: int = 7861):
    """Launch the ARIA application."""
    demo = create_chat_interface()
    demo.launch(
        share=share,
        server_name=server_name,
        server_port=server_port
    )


if __name__ == "__main__":
    launch_app()
