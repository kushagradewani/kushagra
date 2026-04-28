from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'

# ─── Auto-generate resume PDF if not present ────────────────────────────────
def _ensure_resume_pdf():
    pdf_path = os.path.join(app.root_path, 'static', 'files', 'resume.pdf')
    if not os.path.exists(pdf_path):
        try:
            import importlib.util, sys
            spec = importlib.util.spec_from_file_location(
                'generate_resume',
                os.path.join(app.root_path, 'generate_resume.py')
            )
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            mod.build()
            print('✅ resume.pdf auto-generated.')
        except Exception as e:
            print(f'⚠️  Could not auto-generate resume.pdf: {e}')

with app.app_context():
    _ensure_resume_pdf()

# ─── Data ───────────────────────────────────────────────────────────────────

PROFILE = {
    "name": "Alex Mercer",
    "title": "Full-Stack Developer & Creative Technologist",
    "tagline": "Crafting Digital Experiences that Inspire",
    "email": "alex@mercer.dev",
    "location": "San Francisco, CA",
    "github": "https://github.com/alexmercer",
    "linkedin": "https://linkedin.com/in/alexmercer",
    "twitter": "https://twitter.com/alexmercer",
    "stats": {
        "projects": 48,
        "technologies": 25,
        "experience": 6,
        "clients": 32
    }
}

SKILLS = [
    {"name": "Python / Flask / Django", "level": 92},
    {"name": "JavaScript / TypeScript", "level": 88},
    {"name": "React / Next.js", "level": 85},
    {"name": "UI/UX Design", "level": 80},
    {"name": "Machine Learning / AI", "level": 75},
    {"name": "DevOps / Docker / CI-CD", "level": 70},
]

TOOLS = [
    {"name": "Python", "icon": "🐍"},
    {"name": "JavaScript", "icon": "⚡"},
    {"name": "React", "icon": "⚛️"},
    {"name": "Flask", "icon": "🌶️"},
    {"name": "Docker", "icon": "🐳"},
    {"name": "PostgreSQL", "icon": "🐘"},
    {"name": "MongoDB", "icon": "🍃"},
    {"name": "AWS", "icon": "☁️"},
    {"name": "Git", "icon": "🔀"},
    {"name": "Figma", "icon": "🎨"},
    {"name": "TensorFlow", "icon": "🧠"},
    {"name": "Redis", "icon": "🔴"},
]

TIMELINE = [
    {
        "year": "2024 – Present",
        "title": "Senior Full-Stack Developer",
        "org": "NovaTech Solutions",
        "desc": "Leading development of scalable SaaS platforms serving 50K+ users. Architected microservices reducing latency by 40%.",
        "type": "work"
    },
    {
        "year": "2022 – 2024",
        "title": "Full-Stack Engineer",
        "org": "Creative Labs Inc.",
        "desc": "Built award-winning web applications for Fortune 500 clients. Delivered 15+ projects across fintech, health, and e-commerce.",
        "type": "work"
    },
    {
        "year": "2021 – 2022",
        "title": "Frontend Developer",
        "org": "PixelForge Studio",
        "desc": "Designed & developed immersive digital experiences. Specialized in motion design and interactive storytelling.",
        "type": "work"
    },
    {
        "year": "2017 – 2021",
        "title": "B.S. Computer Science",
        "org": "MIT — Massachusetts Institute of Technology",
        "desc": "Graduated with Honors. Focus on Human-Computer Interaction and Distributed Systems. Dean's List 2019–2021.",
        "type": "edu"
    },
]

PROJECTS = [
    {
        "id": 1,
        "slug": "neuralcanvas",
        "title": "NeuralCanvas",
        "category": "ai",
        "year": "2024",
        "role": "Lead Engineer & Designer",
        "team": "Solo Project",
        "duration": "4 months",
        "status": "Live",
        "description": "An AI-powered generative art platform that transforms text prompts into stunning visual artwork using diffusion models and custom neural networks.",
        "long_desc": "NeuralCanvas is a cutting-edge platform where creativity meets artificial intelligence. Users can generate unique artwork, fine-tune styles, and export high-resolution prints. Built with Python, TensorFlow, React, and deployed on AWS with auto-scaling.",
        "overview": "NeuralCanvas was born from a simple question: what if anyone could be an artist? By harnessing the power of Stable Diffusion and custom-trained style models, the platform allows users with zero artistic background to produce gallery-quality artwork simply by describing what they envision. From surrealist dreamscapes to photorealistic portraits, NeuralCanvas bridges imagination and visual output.",
        "problem": "Traditional digital art tools have a steep learning curve. Even powerful tools like Photoshop require years of practice. Meanwhile, generative AI models were mostly accessible only to researchers with GPU clusters. There was a massive gap between AI capability and everyday creative expression.",
        "solution": "I built a web-based platform with an intuitive prompt interface, real-time style previews, and one-click generation. On the backend, a FastAPI service manages a queue of generation jobs, dispatched to GPU workers on AWS EC2 spot instances — keeping costs 70% lower than on-demand pricing.",
        "results": [
            {"metric": "12,000+", "label": "Artworks Generated"},
            {"metric": "3,200", "label": "Registered Users"},
            {"metric": "70%", "label": "Cost Reduction vs. On-demand"},
            {"metric": "4.8 / 5", "label": "Average User Rating"},
        ],
        "challenges": [
            {"title": "GPU Queue Management", "desc": "Managing thousands of concurrent generation requests without users experiencing long waits. Solved with Redis-backed priority queues and auto-scaling spot instance pools."},
            {"title": "Style Consistency", "desc": "Users wanted fine-grained control over art style. Implemented LoRA fine-tuning allowing custom style embeddings trained on as few as 20 reference images."},
            {"title": "Cost Optimisation", "desc": "GPU inference is expensive. Built a smart scheduler that batches similar requests and uses AWS Spot instances, reducing cost-per-generation by 70%."},
        ],
        "features": [
            "Text-to-image generation with 30+ artistic styles",
            "Real-time style preview before full generation",
            "High-resolution export (up to 4K)",
            "Custom style training via LoRA fine-tuning",
            "Public gallery with community voting",
            "API access for developers",
        ],
        "tech": ["Python", "TensorFlow", "React", "FastAPI", "AWS", "Redis"],
        "tech_details": {
            "Frontend": ["React 18", "TypeScript", "Tailwind CSS", "Framer Motion"],
            "Backend": ["Python 3.11", "FastAPI", "Celery", "Redis"],
            "AI/ML": ["Stable Diffusion", "TensorFlow", "LoRA Fine-tuning", "CLIP"],
            "Infrastructure": ["AWS EC2 Spot", "S3", "CloudFront", "Docker", "Nginx"],
        },
        "github": "#",
        "live": "#",
        "featured": True,
        "color_a": "#05e8fc",
        "color_b": "#7c3aed",
        "emoji": "🎨",
    },
    {
        "id": 2,
        "slug": "flowboard",
        "title": "FlowBoard",
        "category": "web",
        "year": "2023",
        "role": "Full-Stack Engineer",
        "team": "3 Developers",
        "duration": "6 months",
        "status": "Live",
        "description": "A real-time collaborative project management tool with Kanban boards, AI task suggestions, and team analytics dashboard.",
        "long_desc": "FlowBoard reinvents team collaboration with real-time sync via WebSockets, AI-powered task prioritization, and beautiful analytics. Handles 10K+ concurrent users with 99.9% uptime.",
        "overview": "FlowBoard started as an internal tool for Creative Labs but quickly became a standalone product after colleagues at other companies requested access. The core insight was that most project management tools are either too simple (sticky notes) or too complex (Jira). FlowBoard hits the sweet spot: powerful yet frictionless.",
        "problem": "Existing project management tools fail distributed teams in two key ways: they either lack real-time sync (causing version conflicts) or are so feature-heavy they require weeks of onboarding. Remote teams lose hours each week reconciling task states and chasing updates.",
        "solution": "FlowBoard uses Socket.io for sub-100ms real-time sync across all clients. A lightweight AI layer (GPT-4 via API) analyses task descriptions and automatically suggests deadlines, assignees, and priority levels — cutting task-creation time by 60%.",
        "results": [
            {"metric": "10,000+", "label": "Concurrent Users"},
            {"metric": "99.9%", "label": "Uptime SLA"},
            {"metric": "60%", "label": "Faster Task Creation"},
            {"metric": "150+", "label": "Teams Onboarded"},
        ],
        "challenges": [
            {"title": "Real-Time Conflict Resolution", "desc": "Multiple users editing the same board simultaneously caused race conditions. Implemented Operational Transformation (OT) to merge concurrent edits without conflicts."},
            {"title": "Scalable WebSocket Architecture", "desc": "Socket.io doesn't scale horizontally out of the box. Built a Redis adapter layer allowing WebSocket state to be shared across multiple Node.js instances behind a load balancer."},
            {"title": "AI Suggestion Latency", "desc": "GPT-4 API calls added 2-3 seconds to task creation. Solved with background processing — suggestions appear as non-blocking overlays after the task is created."},
        ],
        "features": [
            "Real-time Kanban boards with drag-and-drop",
            "AI-powered task suggestions and auto-assignment",
            "Team velocity and burndown analytics",
            "Slack, GitHub, and Jira integrations",
            "Custom workflows and automation rules",
            "Time tracking with Gantt chart export",
        ],
        "tech": ["React", "Node.js", "Socket.io", "PostgreSQL", "Docker"],
        "tech_details": {
            "Frontend": ["React 18", "TypeScript", "Zustand", "react-beautiful-dnd"],
            "Backend": ["Node.js", "Express", "Socket.io", "Bull Queue"],
            "Database": ["PostgreSQL", "Redis", "Prisma ORM"],
            "Infrastructure": ["Docker", "AWS ECS", "RDS", "ALB", "GitHub Actions"],
        },
        "github": "#",
        "live": "#",
        "featured": True,
        "color_a": "#05e8fc",
        "color_b": "#3b82f6",
        "emoji": "📋",
    },
    {
        "id": 3,
        "slug": "cryptolens",
        "title": "CryptoLens",
        "category": "python",
        "year": "2023",
        "role": "Backend Engineer & ML Developer",
        "team": "Solo Project",
        "duration": "3 months",
        "status": "Live",
        "description": "A sophisticated cryptocurrency portfolio tracker with predictive analytics, real-time alerts, and sentiment analysis from social media.",
        "long_desc": "CryptoLens aggregates data from 50+ exchanges, runs LSTM-based price prediction models, and analyzes Reddit/Twitter sentiment. Built with Flask, Celery, and a React dashboard.",
        "overview": "CryptoLens was built after I lost money in the 2022 crypto crash — not because of bad choices, but because I lacked real-time insight into market sentiment. The platform aggregates price data, social chatter, and on-chain metrics into a single intelligent dashboard that alerts users before major moves happen.",
        "problem": "Crypto investors are bombarded with data from dozens of sources — exchanges, Twitter, Reddit, on-chain analytics — but no single tool unifies these signals intelligently. Most dashboards are reactive; they show you what happened, not what might happen.",
        "solution": "Built a data pipeline ingesting 500K+ data points per hour from exchange APIs, Reddit, and Twitter. An LSTM model trained on 3 years of price + sentiment data generates 24-hour price probability distributions. Alerts fire via Telegram and email when confidence thresholds are crossed.",
        "results": [
            {"metric": "500K+", "label": "Data Points / Hour"},
            {"metric": "50+", "label": "Exchanges Integrated"},
            {"metric": "73%", "label": "24h Direction Accuracy"},
            {"metric": "2,400", "label": "Active Subscribers"},
        ],
        "challenges": [
            {"title": "Data Pipeline Reliability", "desc": "Exchange APIs are notoriously unreliable. Built a circuit-breaker pattern with automatic failover to secondary data sources, maintaining 99.5% data completeness."},
            {"title": "LSTM Training at Scale", "desc": "Training on 3 years of 1-minute OHLCV data for 200+ coins required distributed training. Used Ray for parallelisation across 8 GPU nodes on GCP."},
            {"title": "Sentiment Signal Noise", "desc": "Social media is full of bots and pump-and-dump schemes. Built a bot-detection classifier achieving 89% accuracy, filtering noisy signals before they reach the model."},
        ],
        "features": [
            "Real-time portfolio tracking across 50+ exchanges",
            "LSTM price prediction with confidence intervals",
            "Reddit & Twitter sentiment analysis",
            "Telegram & email alert system",
            "On-chain metrics (whale wallets, exchange flows)",
            "Tax report generation (CSV/PDF)",
        ],
        "tech": ["Python", "Flask", "Celery", "React", "MongoDB", "ML"],
        "tech_details": {
            "Frontend": ["React", "Chart.js", "TailwindCSS", "SWR"],
            "Backend": ["Python 3.11", "Flask", "Celery", "Redis", "WebSockets"],
            "ML/Data": ["PyTorch", "LSTM", "BERT Sentiment", "Ray", "Pandas"],
            "Infrastructure": ["MongoDB Atlas", "GCP Cloud Run", "Pub/Sub", "Docker"],
        },
        "github": "#",
        "live": "#",
        "featured": False,
        "color_a": "#05e8fc",
        "color_b": "#10b981",
        "emoji": "📈",
    },
    {
        "id": 4,
        "slug": "eduverse",
        "title": "EduVerse",
        "category": "web",
        "year": "2023",
        "role": "Lead Full-Stack Developer",
        "team": "4 Developers",
        "duration": "8 months",
        "status": "Live",
        "description": "An immersive e-learning platform with 3D interactive lessons, adaptive learning paths, and gamified progress tracking.",
        "long_desc": "EduVerse uses Three.js for 3D visualizations, adaptive algorithms to personalize learning, and gamification to boost engagement by 300%. Serves 5K+ students globally.",
        "overview": "EduVerse reimagines online education by replacing passive video lectures with interactive 3D environments. Students explore molecular structures in VR-like experiences, walk through historical events on a 3D timeline, and solve math problems by manipulating spatial objects — leading to dramatically better retention rates.",
        "problem": "Online learning has a 90%+ dropout rate because passive video content fails to engage modern learners. Students need active, hands-on experiences — but creating interactive 3D educational content has historically required huge budgets and specialised teams.",
        "solution": "Built a modular lesson editor allowing educators to compose 3D scenes using a library of 500+ pre-built interactive components — no coding required. Students interact with scenes via WebGL in-browser with no plugin required. An adaptive algorithm tracks mastery and dynamically adjusts lesson difficulty.",
        "results": [
            {"metric": "5,200+", "label": "Active Students"},
            {"metric": "300%", "label": "Engagement vs. Video"},
            {"metric": "42%", "label": "Better Retention Rate"},
            {"metric": "98", "label": "Net Promoter Score"},
        ],
        "challenges": [
            {"title": "3D Performance on Low-end Devices", "desc": "Three.js scenes were dropping frames on mid-range laptops. Implemented LOD (Level of Detail) switching, frustum culling, and texture atlasing, achieving 60fps on 5-year-old hardware."},
            {"title": "Adaptive Algorithm Design", "desc": "Designing the adaptive learning algorithm required collaboration with two educational psychologists. Final system uses Bayesian Knowledge Tracing (BKT) to model student mastery."},
            {"title": "Real-time Multiplayer Lessons", "desc": "Group lessons with multiple students in the same 3D space required efficient state sync. Used delta-compression with WebSockets, reducing bandwidth by 85%."},
        ],
        "features": [
            "3D interactive lesson environments via WebGL",
            "Adaptive learning paths using Bayesian KT",
            "No-code lesson builder for educators",
            "Real-time multiplayer collaborative sessions",
            "Gamified XP, badges, and leaderboards",
            "Stripe-powered course marketplace",
        ],
        "tech": ["Next.js", "Three.js", "Python", "PostgreSQL", "Stripe"],
        "tech_details": {
            "Frontend": ["Next.js 14", "Three.js", "React Three Fiber", "TypeScript"],
            "Backend": ["Python/FastAPI", "Node.js", "WebSockets", "Celery"],
            "Database": ["PostgreSQL", "Redis", "Prisma", "S3 for assets"],
            "Payments": ["Stripe Connect", "Webhooks", "Subscription billing"],
        },
        "github": "#",
        "live": "#",
        "featured": False,
        "color_a": "#05e8fc",
        "color_b": "#f59e0b",
        "emoji": "🎓",
    },
    {
        "id": 5,
        "slug": "voiceforge",
        "title": "VoiceForge",
        "category": "ai",
        "year": "2024",
        "role": "ML Engineer & API Architect",
        "team": "2 Developers",
        "duration": "5 months",
        "status": "Beta",
        "description": "Real-time voice cloning and synthesis API with emotion detection, accent customization, and multi-language support.",
        "long_desc": "VoiceForge uses transformer-based models to clone voices from 10-second samples. Supports 40+ languages, real-time processing under 200ms, with a comprehensive REST API.",
        "overview": "VoiceForge democratises professional voice production. Podcast creators, game developers, and accessibility-focused apps can clone any voice from a 10-second sample and synthesise natural-sounding speech in 40+ languages — all through a simple REST API that responds in under 200ms.",
        "problem": "High-quality text-to-speech (TTS) is locked behind expensive enterprise contracts, and voice cloning has historically required hours of recorded samples and weeks of training time. Independent creators and small studios simply can't afford professional voice talent for every localisation.",
        "solution": "Fine-tuned YourTTS and VITS architectures on a diverse 50,000-hour multilingual dataset. Built a speaker-encoder that extracts a voice embedding from just 10 seconds of audio. Real-time inference runs on NVIDIA T4 GPUs with TensorRT optimisation, achieving 187ms median latency.",
        "results": [
            {"metric": "187ms", "label": "Median API Latency"},
            {"metric": "40+", "label": "Languages Supported"},
            {"metric": "10 sec", "label": "Minimum Voice Sample"},
            {"metric": "4.7 / 5", "label": "MOS Voice Quality Score"},
        ],
        "challenges": [
            {"title": "Low-latency Inference", "desc": "Initial PyTorch models were taking 1.2s per request. Converted to TensorRT with FP16 quantisation and built a model-warming pool, reducing latency to under 200ms."},
            {"title": "Accent & Emotion Control", "desc": "Users wanted fine-grained control over prosody. Added conditioning vectors for emotion (happy/sad/excited/calm) and regional accents without retraining the base model."},
            {"title": "Abuse Prevention", "desc": "Voice cloning raises serious ethical concerns. Implemented audio watermarking (imperceptible to humans) and a Terms of Service detection layer that flags celebrity voice cloning attempts."},
        ],
        "features": [
            "Voice cloning from 10-second audio samples",
            "Real-time synthesis API (< 200ms latency)",
            "40+ language and accent support",
            "Emotion and prosody control parameters",
            "Audio watermarking for ethical usage",
            "Streaming output for long-form content",
        ],
        "tech": ["Python", "PyTorch", "FastAPI", "Docker", "GCP"],
        "tech_details": {
            "ML Models": ["YourTTS", "VITS", "Speaker Encoder", "TensorRT FP16"],
            "Backend": ["Python 3.11", "FastAPI", "Triton Inference Server"],
            "Infrastructure": ["GCP Cloud Run", "NVIDIA T4 GPUs", "Cloud Storage"],
            "Audio": ["librosa", "soundfile", "ffmpeg", "PyDub"],
        },
        "github": "#",
        "live": "#",
        "featured": True,
        "color_a": "#05e8fc",
        "color_b": "#ec4899",
        "emoji": "🎙️",
    },
    {
        "id": 6,
        "slug": "shopmatrix",
        "title": "ShopMatrix",
        "category": "web",
        "year": "2022",
        "role": "Backend Architect",
        "team": "6 Developers",
        "duration": "10 months",
        "status": "Live",
        "description": "A headless e-commerce engine with dynamic pricing, AI product recommendations, and an advanced inventory management system.",
        "long_desc": "ShopMatrix powers 200+ online stores with a plug-and-play headless architecture. Features ML-based pricing, recommendation engine with 35% conversion boost, and real-time inventory sync.",
        "overview": "ShopMatrix was built to challenge Shopify's dominance in the mid-market e-commerce space. By adopting a headless architecture from day one, ShopMatrix gives merchants full frontend freedom while providing a battle-tested backend for payments, inventory, and fulfilment — all exposed via a powerful GraphQL API.",
        "problem": "Mid-market merchants outgrow Shopify's templates but can't afford custom platforms. They need the flexibility of a custom build with the reliability of an enterprise solution. Existing headless platforms (like Commerce.js) lacked the ML-powered merchandising features that drive conversion.",
        "solution": "Built a GraphQL API-first commerce engine with a pluggable ML recommendation layer. The dynamic pricing engine adjusts prices in real-time based on demand, inventory levels, and competitor data scraped at 15-minute intervals. Merchants connect any frontend (Next.js, Nuxt, mobile) via the GraphQL API.",
        "results": [
            {"metric": "200+", "label": "Active Stores"},
            {"metric": "35%", "label": "Conversion Rate Lift"},
            {"metric": "$12M+", "label": "GMV Processed"},
            {"metric": "99.95%", "label": "API Uptime"},
        ],
        "challenges": [
            {"title": "GraphQL Performance at Scale", "desc": "Deeply nested GraphQL queries were causing N+1 database problems. Implemented DataLoader for request batching and persisted query caching, reducing DB load by 78%."},
            {"title": "Dynamic Pricing Fairness", "desc": "Automated pricing can backfire badly (see Amazon's $1M textbook). Built guardrails with min/max bounds, rate-of-change limits, and human approval workflows for price changes above 15%."},
            {"title": "Multi-warehouse Inventory Sync", "desc": "Real-time inventory across 50+ warehouses required event-driven architecture. Built a Kafka-based event bus ensuring all warehouse states converge within 500ms."},
        ],
        "features": [
            "GraphQL API-first headless architecture",
            "AI-powered product recommendation engine",
            "Real-time dynamic pricing engine",
            "Multi-warehouse inventory management",
            "Stripe, PayPal, and Klarna payments",
            "One-click Vercel/Netlify frontend deployment",
        ],
        "tech": ["Next.js", "Django", "GraphQL", "PostgreSQL", "Elasticsearch"],
        "tech_details": {
            "Frontend": ["Next.js 14", "Apollo Client", "TypeScript", "Vercel"],
            "Backend": ["Django", "Graphene-Django", "Celery", "Kafka"],
            "Database": ["PostgreSQL", "Elasticsearch", "Redis", "S3"],
            "Payments": ["Stripe", "PayPal SDK", "Klarna", "Webhooks"],
        },
        "github": "#",
        "live": "#",
        "featured": False,
        "color_a": "#05e8fc",
        "color_b": "#f97316",
        "emoji": "🛒",
    },
]

BLOG_POSTS = [
    {
        "id": 1,
        "slug": "future-of-ai-in-web-development",
        "title": "The Future of AI in Web Development",
        "subtitle": "How large language models are reshaping how we build, test, and deploy modern web applications",
        "date": "Dec 15, 2024",
        "date_iso": "2024-12-15",
        "excerpt": "How large language models are reshaping how we build, test, and deploy modern web applications — and what it means for developers.",
        "tag": "AI & Tech",
        "tag_color": "#7c3aed",
        "read_time": "5 min read",
        "views": "4.2K",
        "likes": 187,
        "author_note": "This article reflects my personal experience integrating AI tools into production codebases over the past two years.",
        "cover_emoji": "🤖",
        "cover_color_a": "#05e8fc",
        "cover_color_b": "#7c3aed",
        "sections": [
            {
                "type": "intro",
                "content": "Two years ago, GitHub Copilot felt like a novelty. Today, developers who don't use AI assistance are like developers in 2005 who refused to use Google. The shift isn't coming — it's here. And it's not just about autocomplete."
            },
            {
                "type": "heading",
                "content": "Beyond Autocomplete: AI as a Development Partner"
            },
            {
                "type": "text",
                "content": "The first wave of AI coding tools — Copilot, Tabnine — were glorified autocomplete. Impressive, but limited. The second wave is something different entirely. Tools like Cursor, Aider, and Claude's API allow AI to reason about entire codebases, refactor across files, write test suites from docstrings, and even architect systems from scratch given a product brief."
            },
            {
                "type": "text",
                "content": "I recently built the CryptoLens data pipeline (featured in my projects) with ~60% of the boilerplate written by Claude. Not just snippets — entire Flask blueprints, Celery task definitions, and Pytest test files generated from my architectural notes. My job shifted from typing to directing, reviewing, and refining."
            },
            {
                "type": "callout",
                "title": "Key Insight",
                "content": "AI doesn't replace developer judgment — it amplifies it. The developer who understands WHY something should be built a certain way will always outperform the one who just knows HOW to type it."
            },
            {
                "type": "heading",
                "content": "The Testing Revolution"
            },
            {
                "type": "text",
                "content": "Perhaps the most underrated AI impact is on testing. Historically, tests are what developers know they should write but rarely have time for. AI changes this equation completely. Given a function signature and docstring, modern LLMs generate comprehensive Pytest suites in seconds — covering edge cases that even experienced developers miss."
            },
            {
                "type": "code",
                "language": "python",
                "caption": "Example: AI-generated test suite from a function signature",
                "content": '''# Function signature given to Claude:
def calculate_portfolio_risk(positions: list[dict], market_data: dict) -> dict:
    """Calculate VaR, Sharpe ratio, and correlation matrix for a portfolio."""

# Claude generated these tests automatically:
import pytest
from unittest.mock import patch, MagicMock

class TestCalculatePortfolioRisk:
    def test_empty_positions_returns_zero_risk(self):
        result = calculate_portfolio_risk([], {})
        assert result["var_95"] == 0.0
        assert result["sharpe_ratio"] == 0.0

    def test_single_asset_portfolio(self, sample_market_data):
        positions = [{"ticker": "BTC", "value_usd": 10000}]
        result = calculate_portfolio_risk(positions, sample_market_data)
        assert "var_95" in result
        assert "sharpe_ratio" in result
        assert result["correlation_matrix"].shape == (1, 1)

    def test_handles_missing_market_data_gracefully(self):
        positions = [{"ticker": "UNKNOWN_COIN", "value_usd": 500}]
        with pytest.raises(ValueError, match="Market data not found"):
            calculate_portfolio_risk(positions, {})

    @pytest.mark.parametrize("values", [-1000, 0, 0.001])
    def test_invalid_position_values_raise_error(self, values):
        positions = [{"ticker": "ETH", "value_usd": values}]
        with pytest.raises(ValueError):
            calculate_portfolio_risk(positions, {"ETH": [100, 110, 95]})'''
            },
            {
                "type": "heading",
                "content": "Deployment Intelligence"
            },
            {
                "type": "text",
                "content": "CI/CD pipelines are becoming AI-aware. Tools like Trunk.io and Moderne now use ML to predict which tests are most likely to fail given a diff, running them first and cutting CI time by up to 80%. Infrastructure-as-code generation (Terraform, Helm charts) from natural language descriptions is becoming production-ready."
            },
            {
                "type": "text",
                "content": "The frontier that excites me most: AI agents that can autonomously handle on-call incidents. Given access to logs, metrics, and runbooks, early systems can already diagnose and resolve ~30% of common production issues without human intervention."
            },
            {
                "type": "callout",
                "title": "What This Means For You",
                "content": "Senior engineers who master AI collaboration will be 5–10x more productive. Junior engineers who rely on AI without understanding fundamentals will hit a wall. The skill that matters most is knowing when NOT to trust AI output."
            },
            {
                "type": "heading",
                "content": "My Current AI Development Stack"
            },
            {
                "type": "list",
                "items": [
                    "Cursor IDE — for codebase-aware AI pair programming",
                    "Claude API — for architecture discussions and complex reasoning",
                    "GitHub Copilot — for in-flow autocomplete",
                    "Sweep AI — for autonomous PR creation from issue descriptions",
                    "Warp terminal — AI-powered command line assistance",
                ]
            },
            {
                "type": "text",
                "content": "The developer experience in 2025 is genuinely exciting. We're writing less boilerplate, catching more bugs, and shipping faster than ever before. The developers who will struggle aren't those who adopt AI tools — it's those who adopt them without developing the critical eye to know when the AI is confidently wrong."
            },
        ],
        "related_ids": [2, 3],
    },
    {
        "id": 2,
        "slug": "mastering-glassmorphism-2024",
        "title": "Mastering Glassmorphism in 2024",
        "subtitle": "A deep dive into creating stunning glassmorphism UI effects with CSS backdrop-filter and modern techniques",
        "date": "Nov 28, 2024",
        "date_iso": "2024-11-28",
        "excerpt": "A deep dive into creating stunning glassmorphism UI effects with CSS backdrop-filter and modern techniques that work across all browsers.",
        "tag": "Design",
        "tag_color": "#ec4899",
        "read_time": "4 min read",
        "views": "6.8K",
        "likes": 312,
        "author_note": "All techniques in this article are tested in Chrome 120, Firefox 121, Safari 17, and Edge 120.",
        "cover_emoji": "🪟",
        "cover_color_a": "#05e8fc",
        "cover_color_b": "#ec4899",
        "sections": [
            {
                "type": "intro",
                "content": "Glassmorphism took the design world by storm in 2020 with iOS 14's frosted-glass UI. Four years later, it's matured from a trendy gimmick into a sophisticated design language — but most implementations still get it wrong. Here's the definitive guide to doing it right in 2024."
            },
            {
                "type": "heading",
                "content": "The Core: backdrop-filter"
            },
            {
                "type": "text",
                "content": "The magic of glassmorphism lives in a single CSS property: backdrop-filter. Unlike filter (which applies effects to the element itself), backdrop-filter applies visual effects to everything behind the element. The blur() function creates the frosted glass illusion."
            },
            {
                "type": "code",
                "language": "css",
                "caption": "The foundational glassmorphism recipe",
                "content": '''.glass-card {
  /* The magic trio */
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(16px) saturate(180%);
  -webkit-backdrop-filter: blur(16px) saturate(180%);
  
  /* Subtle border catches the light */
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 16px;
  
  /* Depth via shadow */
  box-shadow:
    0 8px 32px rgba(0, 0, 0, 0.4),
    inset 0 1px 0 rgba(255, 255, 255, 0.1);
}

/* The element BEHIND must have colour for blur to work */
.glass-parent {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}'''
            },
            {
                "type": "callout",
                "title": "Critical Mistake",
                "content": "backdrop-filter only creates a visible blur effect if the element behind it has colour or imagery. Blurring a white background over a white parent looks like nothing."
            },
            {
                "type": "heading",
                "content": "The Neon Glassmorphism Variant"
            },
            {
                "type": "text",
                "content": "Standard glassmorphism uses white/light colours, which works great on light gradients. For dark UIs — like this portfolio — you need the neon variant: dark semi-transparent backgrounds with coloured glowing borders instead of white light borders."
            },
            {
                "type": "code",
                "language": "css",
                "caption": "Dark neon glassmorphism — used throughout this portfolio",
                "content": '''.glass-card-neon {
  background: rgba(25, 28, 36, 0.6);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  
  /* Cyan glow border instead of white */
  border: 1px solid rgba(5, 232, 252, 0.15);
  border-radius: 16px;
  
  box-shadow:
    0 8px 32px rgba(0, 0, 0, 0.4),
    /* Outer glow */
    0 0 0 1px rgba(5, 232, 252, 0.05);
  
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.glass-card-neon:hover {
  border-color: rgba(5, 232, 252, 0.4);
  box-shadow:
    0 8px 32px rgba(0, 0, 0, 0.4),
    /* Amplified glow on hover */
    0 0 20px rgba(5, 232, 252, 0.3),
    0 0 40px rgba(5, 232, 252, 0.15);
  transform: translateY(-4px);
}'''
            },
            {
                "type": "heading",
                "content": "Performance Considerations"
            },
            {
                "type": "text",
                "content": "backdrop-filter triggers GPU compositing, which can tank performance if misused. Every element with backdrop-filter creates a new stacking context and forces the browser to render a 'snapshot' of everything behind it on every frame. Here's how to keep it fast:"
            },
            {
                "type": "list",
                "items": [
                    "Limit backdrop-filter to 5–8 elements on screen at once",
                    "Use will-change: backdrop-filter only when animating the property",
                    "Avoid combining with complex CSS animations on the same element",
                    "Test on mid-range mobile — iPhone 12 handles it fine, Android mid-range varies",
                    "Provide a fallback: @supports not (backdrop-filter: blur(1px)) { background: rgba(25,28,36,0.95); }",
                ]
            },
            {
                "type": "code",
                "language": "css",
                "caption": "Progressive enhancement with @supports fallback",
                "content": '''.glass-card {
  /* Fallback for unsupported browsers */
  background: rgba(25, 28, 36, 0.92);
  border: 1px solid rgba(5, 232, 252, 0.15);
  border-radius: 16px;
}

/* Enhanced version for supporting browsers */
@supports (backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px)) {
  .glass-card {
    background: rgba(25, 28, 36, 0.6);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
  }
}'''
            },
            {
                "type": "text",
                "content": "Glassmorphism done well is genuinely beautiful and creates a sense of depth and lightness that flat design simply can't achieve. The key is restraint: use it to elevate content, not as decoration for its own sake."
            },
        ],
        "related_ids": [1, 3],
    },
    {
        "id": 3,
        "slug": "building-scalable-python-microservices",
        "title": "Building Scalable Python Microservices",
        "subtitle": "Step-by-step guide to designing, building, and deploying production-grade microservices with FastAPI and Docker",
        "date": "Nov 10, 2024",
        "date_iso": "2024-11-10",
        "excerpt": "Step-by-step guide to designing, building, and deploying production-grade microservices with FastAPI and Docker that handle real production traffic.",
        "tag": "Backend",
        "tag_color": "#10b981",
        "read_time": "8 min read",
        "views": "9.1K",
        "likes": 428,
        "author_note": "Architecture patterns described here are battle-tested in NovaTech's production infrastructure serving 50K+ users.",
        "cover_emoji": "⚙️",
        "cover_color_a": "#05e8fc",
        "cover_color_b": "#10b981",
        "sections": [
            {
                "type": "intro",
                "content": "Microservices are seductive on paper and brutal in practice. I've built three production microservice systems — and learned the hard lessons so you don't have to. This is the guide I wish existed when I started: not the happy-path tutorial, but the real-world one with all the sharp edges."
            },
            {
                "type": "heading",
                "content": "When NOT to Use Microservices"
            },
            {
                "type": "text",
                "content": "Before diving in, let's be honest: microservices are overkill for 80% of projects. If you have fewer than 5 developers, fewer than 100K daily active users, or a domain that isn't naturally partitioned into independent units — start with a modular monolith. You can always extract services later."
            },
            {
                "type": "callout",
                "title": "The Real Microservices Threshold",
                "content": "Microservices make sense when: (1) different parts of your system need to scale independently, (2) different teams own different domains, or (3) you need polyglot technology choices per service. Otherwise, a well-structured monolith wins every time."
            },
            {
                "type": "heading",
                "content": "The FastAPI Service Template"
            },
            {
                "type": "text",
                "content": "FastAPI has become the gold standard for Python microservices. It's async-native, auto-generates OpenAPI docs, has Pydantic validation built in, and is 2–3x faster than Flask for I/O-bound workloads. Here's my battle-tested service structure:"
            },
            {
                "type": "code",
                "language": "python",
                "caption": "Production FastAPI service structure",
                "content": '''# Project structure
# service/
# ├── app/
# │   ├── api/
# │   │   ├── deps.py          # Dependency injection
# │   │   ├── v1/
# │   │   │   ├── router.py    # API route definitions
# │   │   │   └── endpoints/   # Endpoint handlers
# │   ├── core/
# │   │   ├── config.py        # Pydantic Settings
# │   │   └── security.py      # Auth helpers
# │   ├── models/              # SQLAlchemy models
# │   ├── schemas/             # Pydantic schemas
# │   ├── services/            # Business logic layer
# │   └── main.py              # App factory
# ├── tests/
# ├── Dockerfile
# └── docker-compose.yml

# app/main.py
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.api.v1.router import api_router
from app.core.config import settings
from app.db.session import engine
from app.models import Base

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: initialise DB, warm caches, connect to message broker
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Shutdown: close connections gracefully
    await engine.dispose()

app = FastAPI(
    title=settings.SERVICE_NAME,
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(api_router, prefix="/api/v1")'''
            },
            {
                "type": "heading",
                "content": "Inter-Service Communication"
            },
            {
                "type": "text",
                "content": "This is where most microservice architectures go wrong. There are two patterns: synchronous (HTTP/gRPC — service A waits for service B) and asynchronous (message queues — service A fires and forgets). The rule: use sync for queries that need an immediate response, async for commands that trigger side effects."
            },
            {
                "type": "code",
                "language": "python",
                "caption": "Async inter-service messaging with Redis Pub/Sub",
                "content": '''import asyncio
import json
import redis.asyncio as redis
from app.core.config import settings

class MessageBus:
    """Simple async message bus using Redis Pub/Sub."""

    def __init__(self):
        self.client = redis.from_url(settings.REDIS_URL)
        self._handlers: dict[str, list] = {}

    async def publish(self, event_type: str, payload: dict) -> None:
        """Publish an event to all subscribers."""
        message = json.dumps({
            "event": event_type,
            "payload": payload,
            "timestamp": asyncio.get_event_loop().time()
        })
        await self.client.publish(f"events:{event_type}", message)

    def subscribe(self, event_type: str):
        """Decorator to register an event handler."""
        def decorator(func):
            self._handlers.setdefault(event_type, []).append(func)
            return func
        return decorator

    async def listen(self) -> None:
        """Start listening for events."""
        pubsub = self.client.pubsub()
        channels = [f"events:{et}" for et in self._handlers]
        await pubsub.subscribe(*channels)
        async for message in pubsub.listen():
            if message["type"] == "message":
                data = json.loads(message["data"])
                event_type = data["event"]
                for handler in self._handlers.get(event_type, []):
                    await handler(data["payload"])

bus = MessageBus()

# In Order Service:
@bus.subscribe("payment.completed")
async def handle_payment_completed(payload: dict):
    order_id = payload["order_id"]
    await fulfil_order(order_id)  # Trigger fulfilment pipeline'''
            },
            {
                "type": "heading",
                "content": "Health Checks, Observability & Circuit Breakers"
            },
            {
                "type": "text",
                "content": "A microservice that fails silently is worse than one that crashes loudly. Every service needs three things: a /health endpoint (for load balancer checks), structured logging (for Datadog/CloudWatch), and circuit breakers (to stop cascade failures when a dependency goes down)."
            },
            {
                "type": "list",
                "items": [
                    "Health check: GET /health → {status: ok, db: ok, cache: ok, version: 1.0.0}",
                    "Structured logs: Use structlog with JSON output — never print() in production",
                    "Circuit breaker: tenacity library with exponential backoff for external HTTP calls",
                    "Distributed tracing: OpenTelemetry with Jaeger/Tempo — trace requests across services",
                    "Metrics: Prometheus + Grafana for request rates, latencies, and error rates",
                ]
            },
            {
                "type": "text",
                "content": "The single most valuable investment you can make in a microservice system is observability. You cannot debug what you cannot see. I've seen teams spend weeks hunting bugs that Datadog APM would have pinpointed in minutes."
            },
            {
                "type": "heading",
                "content": "Dockerising for Production"
            },
            {
                "type": "code",
                "language": "dockerfile",
                "caption": "Production-grade multi-stage Dockerfile",
                "content": '''# Stage 1: Build dependencies
FROM python:3.11-slim AS builder
WORKDIR /app

# Install build deps
RUN apt-get update && apt-get install -y --no-install-recommends gcc

# Install Python deps in a venv
COPY requirements.txt .
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
RUN pip install --no-cache-dir -r requirements.txt

# Stage 2: Runtime (much smaller image)
FROM python:3.11-slim AS runtime
WORKDIR /app

# Copy only the venv from builder
COPY --from=builder /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Copy application code
COPY app/ ./app/

# Run as non-root user (security!)
RUN adduser --disabled-password --gecos "" appuser
USER appuser

EXPOSE 8000

# Use gunicorn with uvicorn workers for production
CMD ["gunicorn", "app.main:app",
     "-w", "4",
     "-k", "uvicorn.workers.UvicornWorker",
     "--bind", "0.0.0.0:8000",
     "--timeout", "60",
     "--keep-alive", "5",
     "--log-level", "info"]'''
            },
            {
                "type": "text",
                "content": "Microservices done well are genuinely powerful — but the operational complexity cost is real. Invest in your observability stack before you need it. Define your service boundaries carefully. And always ask: would a modular monolith serve us just as well? Sometimes the answer is yes, and that's perfectly fine."
            },
        ],
        "related_ids": [1, 2],
    },
]

# ─── Routes ──────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    featured = [p for p in PROJECTS if p.get('featured')][:3]
    return render_template('index.html', profile=PROFILE, featured=featured, blog=BLOG_POSTS[:2])

@app.route('/about')
def about():
    return render_template('about.html', profile=PROFILE, skills=SKILLS, tools=TOOLS, timeline=TIMELINE)

@app.route('/projects')
def projects():
    category = request.args.get('cat', 'all')
    return render_template('projects.html', projects=PROJECTS, active_cat=category, profile=PROFILE)

@app.route('/projects/<slug>')
def project_detail(slug):
    project = next((p for p in PROJECTS if p['slug'] == slug), None)
    if not project:
        return render_template('404.html', profile=PROFILE), 404
    others = [p for p in PROJECTS if p['id'] != project['id']][:3]
    return render_template('project_detail.html', project=project, others=others, profile=PROFILE)

@app.route('/resume')
def resume():
    return render_template('resume.html', profile=PROFILE, skills=SKILLS, timeline=TIMELINE)

@app.route('/download-resume')
def download_resume():
    return send_from_directory('static/files', 'resume.pdf', as_attachment=True)

@app.route('/book-call', methods=['GET', 'POST'])
def book_call():
    if request.method == 'POST':
        name     = request.form.get('name', '').strip()
        email    = request.form.get('email', '').strip()
        date     = request.form.get('date', '').strip()
        time     = request.form.get('time', '').strip()
        call_type= request.form.get('call_type', '').strip()
        topic    = request.form.get('topic', '').strip()
        message  = request.form.get('message', '').strip()

        if not all([name, email, date, time]):
            flash('Please fill in all required fields.', 'error')
        elif '@' not in email:
            flash('Please enter a valid email address.', 'error')
        else:
            flash(f"🎉 Booking confirmed, {name}! Your {call_type or '30-min'} call is scheduled for {date} at {time} PST. Check your email for the meeting link.", 'success')
            return redirect(url_for('book_call'))
    return render_template('book_call.html', profile=PROFILE)


@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name    = request.form.get('name', '').strip()
        email   = request.form.get('email', '').strip()
        subject = request.form.get('subject', '').strip()
        message = request.form.get('message', '').strip()
        if not all([name, email, message]):
            flash('Please fill in all required fields.', 'error')
        elif '@' not in email:
            flash('Please enter a valid email address.', 'error')
        else:
            flash(f"Thanks {name}! Your message has been sent. I'll get back to you within 24 hours.", 'success')
            return redirect(url_for('contact'))
    return render_template('contact.html', profile=PROFILE)

@app.route('/blog')
def blog():
    tag = request.args.get('tag', 'all')
    return render_template('blog.html', posts=BLOG_POSTS, profile=PROFILE, active_tag=tag)

@app.route('/blog/<slug>')
def blog_detail(slug):
    post = next((p for p in BLOG_POSTS if p['slug'] == slug), None)
    if not post:
        return render_template('404.html', profile=PROFILE), 404
    related = [p for p in BLOG_POSTS if p['id'] in post.get('related_ids', [])]
    return render_template('blog_detail.html', post=post, related=related, profile=PROFILE)

@app.errorhandler(404)
def not_found(e):
    return render_template('404.html', profile=PROFILE), 404

if __name__ == '__main__':
    app.run(host="0.0.0.0",debug=True)
