"""Nakuba Configuration - Open-Weight Model Settings"""

# Runtime Models (Equal Access Policy Compliant)
PRIMARY_MODEL = {
    "name": "llama3.1:8b",
    "provider": "ollama",
    "access_type": "local",  # No API key needed
    "estimated_cost_per_run": "$0"
}

ALTERNATIVE_MODEL = {
    "name": "mistral-7b-instruct-v0.3",
    "provider": "open_webui",
    "access_type": "free_tier_api",
    "estimated_cost_per_run": "$0"  # Free tier only
}

# Model Specifications (Free/Open Access)
MODEL_SPECS = {
    "llama3.1_8b": {
        "context_window": 128_000,
        "max_input_tokens": 4096,
        "max_output_tokens": 4096,
        "param_free": True,
        "open_weight_license": "Apache 2.0 compatible"
    },
    "mistral_7b": {
        "context_window": 32_000,
        "max_input_tokens": 8192,
        "max_output_tokens": 4096,
        "param_free": True,
        "open_weight_license": "Open WebUI free tier"
    }
}

# Human Checkpoint Thresholds (Enforced by Design)
CHECKPOINT_THRESHOLDS = {
    "insight_validation": {
        "min_confidence_for_auto_approve": 0.95,  # Auto-approve only above this (rare)
        "require_explicit_approval": True,         # Human MUST approve at all times
        "pause_duration_seconds": 30               # Wait for human input
    },
    "build_decision": {
        "require_explicit_hypothesis": True,       # Founder must state hypothesis first
        "auto_approve": False                       # Never auto-approve builds
    }
}

# Time Savings Configuration (For Reporting)
TIME_SAVINGS = {
    "hours_saved_per_week": 14,
    "measurement_method": "Pilot data from real founder interviews",
    "baseline_hours_per_interview": 3.0,
    "optimized_hours_per_interview": 0.25
}

# Local Context Data (Public Sources Only)
AFRICA_CONTEXT = {
    "markets_supported": ["Nigeria", "Ghana", "Kenya", "South Africa"],
    "inspiration_sources": [
        "Africa MSME Pulse 2024 Report",
        "Startup Graveyard Report 2024",
        "Geopolitical & Economic Data (public)"
    ],
    "cultural_markers": {
        "payment_methods": ["cash transfers", "mobile money", "credit cards"],
        "infrastructure_factors": ["load shedding", "internet stability"],
        "business_patterns": ["relationship-based purchasing", "informal networks"]
    }
}
