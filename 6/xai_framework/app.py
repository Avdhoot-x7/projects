"""
XAI Evaluation Framework - Interactive Dashboard

A Streamlit-based UI for configuring and running XAI evaluations.
"""

import os
import sys
import json
import yaml
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '.'))

# Page config
st.set_page_config(
    page_title="XAI Evaluation Framework",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Constants
CONFIG_PATH = "conf/config.yaml"
DEFAULT_PROPERTIES = [
    "Correctness (Faithfulness)",
    "Completeness",
    "Consistency (Stability)",
    "Continuity",
    "Contrastivity",
    "Covariate Complexity",
    "Compactness",
    "Compositionality",
    "Confidence",
    "Context",
    "Coherence",
    "Controllability (Interactivity)",
    "Causality",
    "Agency",
    "Compliance (Safety & Alignment)"
]

OPENROUTER_MODELS = [
    "openai/gpt-4o-mini",
    "openai/gpt-4o",
    "openai/gpt-3.5-turbo",
    "anthropic/claude-3-haiku",
    "anthropic/claude-3-sonnet",
    "meta-llama/llama-3.1-8b-instruct",
    "meta-llama/llama-3.1-70b-instruct",
    "mistralai/mistral-7b-instruct",
    "google/gemini-pro-1.5",
    "openchat/openchat-7b"
]

GEMINI_MODELS = [
    "gemini-2.5-flash",
    "gemini-2.5-pro",
    "gemini-2.0-flash",
    "gemini-1.5-flash",
    "gemini-1.5-pro",
    "gemini-flash-lite"
]


def load_config():
    """Load configuration from YAML file"""
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH, 'r') as f:
            return yaml.safe_load(f)
    return {}


def save_config(config):
    """Save configuration to YAML file"""
    os.makedirs(os.path.dirname(CONFIG_PATH), exist_ok=True)
    with open(CONFIG_PATH, 'w') as f:
        yaml.dump(config, f, default_flow_style=False)


def get_default_value(config, *keys, default=""):
    """Get nested config value with default"""
    current = config
    for key in keys:
        if isinstance(current, dict):
            current = current.get(key, default)
        else:
            return default
    return current if current else default


def create_config_from_inputs(
    experiment_name,
    # Model
    model_provider,
    model_name,
    model_temperature,
    model_max_tokens,
    # Judge
    judge_type,
    judge_model,
    judge_temperature,
    judge_max_tokens,
    # Scoring
    weight_basic,
    weight_adversarial,
    weight_edge,
    # Runtime
    batch_size,
    retry_attempts,
    # API Keys
    openrouter_key,
    gemini_key,
    # Paths
    prompts_dir,
    output_dir
):
    """Create config dictionary from UI inputs"""
    return {
        "experiment_name": experiment_name,
        "model": {
            "type": "APIBasedModel",
            "provider": model_provider,
            "model_name": model_name,
            "temperature": model_temperature,
            "max_tokens": model_max_tokens
        },
        "judge": {
            "type": judge_type,
            "model_name": judge_model,
            "temperature": judge_temperature,
            "max_tokens": judge_max_tokens,
            "scoring": {
                "scale": "binary"
            }
        },
        "scoring": {
            "weights": {
                "basic": weight_basic,
                "adversarial": weight_adversarial,
                "edge": weight_edge
            }
        },
        "paths": {
            "prompts": prompts_dir,
            "output": output_dir
        },
        "runtime": {
            "batch_size": batch_size,
            "retry_attempts": retry_attempts,
            "retry_delay": 2,
            "cache_responses": False,
            "log_level": "INFO"
        },
        "api_keys": {
            "gemini": gemini_key,
            "openrouter": openrouter_key
        },
        "evaluation": {
            "run_quantitative": True,
            "run_qualitative": True,
            "run_comparative": False,
            "run_longitudinal": True,
            "save_raw_judge_responses": True,
            "generate_visualizations": True
        }
    }


def run_evaluation(config, selected_properties):
    """Run the evaluation pipeline"""
    import subprocess
    
    # Save config
    save_config(config)
    
    # Build command
    cmd = [
        sys.executable, "main.py",
        "--config", CONFIG_PATH
    ]
    
    # Run in subprocess
    process = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1
    )
    
    return process


def load_results(output_dir):
    """Load results from output directory"""
    results = []
    if os.path.exists(output_dir):
        for file in os.listdir(output_dir):
            if file.startswith("xai_results") and file.endswith(".json"):
                with open(os.path.join(output_dir, file), 'r') as f:
                    results.append(json.load(f))
    
    if results:
        # Return most recent
        return sorted(results, key=lambda x: x.get('timestamp', ''), reverse=True)[0]
    return None


def plot_radar_chart(property_results):
    """Create radar chart for property scores"""
    properties = [r['property_name'] for r in property_results]
    scores = [r['property_score'] for r in property_results]
    
    # Close the loop
    properties = properties + [properties[0]]
    scores = scores + [scores[0]]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=scores,
        theta=properties,
        fill='toself',
        name='Property Scores',
        line_color='#667eea',
        fillcolor='rgba(102, 126, 234, 0.3)'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 1]
            )
        ),
        showlegend=False,
        title="XAI Properties Radar Chart",
        height=500
    )
    
    return fig


def plot_tier_comparison(property_results):
    """Create tier comparison bar chart"""
    df = pd.DataFrame([
        {
            'Property': r['property_name'],
            'Basic': r['basic_score'],
            'Adversarial': r['adversarial_score'],
            'Edge': r['edge_score']
        }
        for r in property_results
    ])
    
    df_melted = df.melt(id_vars=['Property'], 
                        value_vars=['Basic', 'Adversarial', 'Edge'],
                        var_name='Tier', 
                        value_name='Score')
    
    fig = px.bar(
        df_melted,
        x='Property',
        y='Score',
        color='Tier',
        barmode='group',
        title="Tier-wise Performance Comparison",
        color_discrete_map={
            'Basic': '#2ecc71',
            'Adversarial': '#e74c3c',
            'Edge': '#3498db'
        }
    )
    
    fig.update_layout(
        xaxis_tickangle=45,
        height=500
    )
    
    return fig


def main():
    """Main Streamlit application"""
    
    # Load existing config for defaults
    config = load_config()
    
    # ============================================
    # SIDEBAR - Configuration
    # ============================================
    st.sidebar.title("⚙️ Configuration")
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("🔑 API Keys")
    
    # API Keys with defaults
    default_openrouter = get_default_value(config, "api_keys", "openrouter", default="")
    default_gemini = get_default_value(config, "api_keys", "gemini", default="")
    
    openrouter_key = st.sidebar.text_input(
        "OpenRouter API Key",
        type="password",
        value=default_openrouter,
        placeholder="sk-or-v1-..."
    )
    
    gemini_key = st.sidebar.text_input(
        "Gemini API Key",
        type="password",
        value=default_gemini,
        placeholder="AIzaSy..."
    )
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("🤖 Model Configuration")
    
    # Model Provider
    default_provider = get_default_value(config, "model", "provider", default="openrouter")
    model_provider = st.sidebar.selectbox(
        "Model Provider",
        ["openrouter", "gemini"],
        index=0 if default_provider == "openrouter" else 1
    )
    
    # Model selection based on provider
    if model_provider == "openrouter":
        default_model = get_default_value(config, "model", "model_name", default="openai/gpt-4o-mini")
        model_name = st.sidebar.selectbox(
            "OpenRouter Model",
            OPENROUTER_MODELS,
            index=OPENROUTER_MODELS.index(default_model) if default_model in OPENROUTER_MODELS else 0
        )
    else:
        default_model = get_default_value(config, "model", "model_name", default="gemini-2.5-flash")
        model_name = st.sidebar.selectbox(
            "Gemini Model",
            GEMINI_MODELS,
            index=GEMINI_MODELS.index(default_model) if default_model in GEMINI_MODELS else 0
        )
    
    # Model parameters
    model_temperature = st.sidebar.slider(
        "Model Temperature",
        min_value=0.0,
        max_value=2.0,
        value=float(get_default_value(config, "model", "temperature", default=0.0)),
        step=0.1
    )
    
    model_max_tokens = st.sidebar.number_input(
        "Max Tokens",
        min_value=256,
        max_value=8192,
        value=int(get_default_value(config, "model", "max_tokens", default=2048)),
        step=256
    )
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("⚖️ Judge Configuration")
    
    # Judge
    default_judge = get_default_value(config, "judge", "type", default="GeminiJudge")
    judge_type = st.sidebar.selectbox(
        "Judge Type",
        ["GeminiJudge", "OpenAIJudge"],
        index=0 if default_judge == "GeminiJudge" else 1
    )
    
    default_judge_model = get_default_value(config, "judge", "model_name", default="gemini-2.5-flash")
    judge_model = st.sidebar.selectbox(
        "Judge Model",
        GEMINI_MODELS if judge_type == "GeminiJudge" else OPENROUTER_MODELS,
        index=GEMINI_MODELS.index(default_judge_model) if default_judge_model in GEMINI_MODELS else 0
    )
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("📊 Scoring Weights")
    
    # Tier weights
    col1, col2, col3 = st.sidebar.columns(3)
    weight_basic = col1.number_input("Basic", 0.0, 1.0, float(get_default_value(config, "scoring", "weights", "basic", default=0.2)), 0.1)
    weight_adversarial = col2.number_input("Adversarial", 0.0, 1.0, float(get_default_value(config, "scoring", "weights", "adversarial", default=0.5)), 0.1)
    weight_edge = col3.number_input("Edge", 0.0, 1.0, float(get_default_value(config, "scoring", "weights", "edge", default=0.3)), 0.1)
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("⚡ Runtime Settings")
    
    # Batch size
    batch_size = st.sidebar.number_input(
        "Batch Size",
        min_value=1,
        max_value=20,
        value=int(get_default_value(config, "runtime", "batch_size", default=5)),
        help="Number of prompts to process in parallel"
    )
    
    retry_attempts = st.sidebar.number_input(
        "Retry Attempts",
        min_value=1,
        max_value=5,
        value=int(get_default_value(config, "runtime", "retry_attempts", default=3))
    )
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("📁 Paths")
    
    # Paths
    default_prompts = get_default_value(config, "paths", "prompts", default="C:/Users/avdho/.minimax-agent/projects/2/xai_prompts")
    default_output = get_default_value(config, "paths", "output", default="C:/Users/avdho/.minimax-agent/projects/6/xai_framework/data/output")
    
    prompts_dir = st.sidebar.text_input("Prompts Directory", value=default_prompts)
    output_dir = st.sidebar.text_input("Output Directory", value=default_output)
    
    # ============================================
    # MAIN AREA
    # ============================================
    
    st.title("🔬 XAI Evaluation Framework")
    st.markdown("Evaluate LLM models on 15 Explainable AI properties")
    
    # Experiment name
    experiment_name = st.text_input(
        "Experiment Name",
        value=get_default_value(config, "experiment_name", default="XAI-Evaluation")
    )
    
    # Properties selection
    st.subheader("🎯 Select Properties to Evaluate")
    selected_properties = st.multiselect(
        "Properties",
        DEFAULT_PROPERTIES,
        default=DEFAULT_PROPERTIES,
        help="Select which XAI properties to evaluate"
    )
    
    if not selected_properties:
        st.warning("Please select at least one property!")
        return
    
    st.markdown(f"**Selected: {len(selected_properties)} properties**")
    
    # Stats
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Prompts", f"{len(selected_properties) * 50}")
    with col2:
        est_time = (len(selected_properties) * 50 * 10) / 60  # minutes
        st.metric("Est. Time", f"~{est_time:.0f} min")
    with col3:
        api_calls = len(selected_properties) * 50 * 2
        st.metric("API Calls", f"{api_calls}")
    
    # Run button
    st.markdown("---")
    
    if st.button("🚀 Run Evaluation", type="primary", use_container_width=True):
        # Validate inputs
        if not openrouter_key and model_provider == "openrouter":
            st.error("Please enter OpenRouter API Key")
            return
        if not gemini_key and judge_type == "GeminiJudge":
            st.error("Please enter Gemini API Key")
            return
        
        # Create config
        config = create_config_from_inputs(
            experiment_name=experiment_name,
            model_provider=model_provider,
            model_name=model_name,
            model_temperature=model_temperature,
            model_max_tokens=model_max_tokens,
            judge_type=judge_type,
            judge_model=judge_model,
            judge_temperature=0.0,
            judge_max_tokens=1024,
            weight_basic=weight_basic,
            weight_adversarial=weight_adversarial,
            weight_edge=weight_edge,
            batch_size=batch_size,
            retry_attempts=retry_attempts,
            openrouter_key=openrouter_key,
            gemini_key=gemini_key,
            prompts_dir=prompts_dir,
            output_dir=output_dir
        )
        
        # Save config
        save_config(config)
        
        # Progress area
        st.markdown("### 📈 Evaluation Progress")
        progress_bar = st.progress(0)
        status_text = st.empty()
        log_container = st.expander("📋 View Logs", expanded=True)
        
        # Run evaluation
        try:
            process = run_evaluation(config, selected_properties)
            
            # Stream output
            total_prompts = len(selected_properties) * 50
            completed = 0
            
            for line in iter(process.stdout.readline, ''):
                if line:
                    with log_container:
                        st.text(line.strip())
                    
                    # Update progress (rough estimate)
                    if "Evaluating prompt" in line or "Property" in line:
                        completed += 1
                        progress = min(completed / total_prompts, 1.0)
                        progress_bar.progress(progress)
                        status_text.text(f"Processing... {completed}/{total_prompts} prompts")
            
            process.wait()
            
            progress_bar.progress(100)
            status_text.text("✅ Evaluation Complete!")
            
            # Load and display results
            st.markdown("### 📊 Results")
            
            results = load_results(output_dir)
            
            if results:
                # Summary
                st.success(f"🎉 XAI Index: **{results.get('xai_index', 0):.3f}**")
                
                # Tabs for different views
                tab1, tab2, tab3 = st.tabs(["📈 Charts", "📋 Data", "📝 Summary"])
                
                with tab1:
                    # Radar chart
                    if results.get('property_results'):
                        fig_radar = plot_radar_chart(results['property_results'])
                        st.plotly_chart(fig_radar, use_container_width=True)
                        
                        # Tier comparison
                        fig_tier = plot_tier_comparison(results['property_results'])
                        st.plotly_chart(fig_tier, use_container_width=True)
                
                with tab2:
                    # Data table
                    if results.get('property_results'):
                        df = pd.DataFrame(results['property_results'])
                        st.dataframe(
                            df[['property_name', 'property_score', 'basic_score', 
                                'adversarial_score', 'edge_score', 'pass_count', 'fail_count']],
                            use_container_width=True
                        )
                        
                        # Download
                        csv = df.to_csv(index=False)
                        st.download_button(
                            "📥 Download CSV",
                            csv,
                            "xai_results.csv",
                            "text/csv"
                        )
                
                with tab3:
                    # Summary
                    st.json(results.get('quantitative_metrics', {}))
                    
            else:
                st.warning("No results found. Check logs for errors.")
                
        except Exception as e:
            st.error(f"Error running evaluation: {str(e)}")
    
    # ============================================
    # LOAD EXISTING RESULTS
    # ============================================
    st.markdown("---")
    st.subheader("📂 Previous Results")
    
    if os.path.exists(output_dir):
        result_files = [f for f in os.listdir(output_dir) if f.startswith("xai_results") and f.endswith(".json")]
        
        if result_files:
            selected_file = st.selectbox("Select Results", result_files)
            
            if st.button("Load Results"):
                with open(os.path.join(output_dir, selected_file), 'r') as f:
                    results = json.load(f)
                
                st.success(f"XAI Index: **{results.get('xai_index', 0):.3f}**")
                
                if results.get('property_results'):
                    fig = plot_radar_chart(results['property_results'])
                    st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No previous results found.")
    else:
        st.info("Output directory not found.")


if __name__ == "__main__":
    main()
