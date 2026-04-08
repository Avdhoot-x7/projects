"""
Visualization Layer for XAI Evaluation Framework

This module provides:
- ResultPlotter: Generates charts and visualizations from evaluation results
- VisualizationConfig: Configuration for visualizations
"""

import os
import logging
from typing import Dict, List, Any, Optional
from datetime import datetime

import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

from src.core.interfaces import FrameworkResult, PropertyResult

logger = logging.getLogger(__name__)


# Set style
plt.style.use('seaborn-v0_8-whitegrid')


class VisualizationConfig:
    """Configuration for visualizations"""
    
    def __init__(
        self,
        output_dir: str,
        format: str = "png",
        dpi: int = 300,
        figure_size: tuple = (10, 6),
        color_scheme: str = "default"
    ):
        self.output_dir = output_dir
        self.format = format
        self.dpi = dpi
        self.figure_size = figure_size
        self.color_scheme = color_scheme
        
        # Ensure output directory exists
        os.makedirs(output_dir, exist_ok=True)
    
    def get_colors(self, n: int) -> List[str]:
        """Get color palette"""
        if self.color_scheme == "default":
            return plt.cm.tab20(np.linspace(0, 1, n))
        elif self.color_scheme == "pastel":
            return plt.cm.Pastel1(np.linspace(0, 1, min(n, 9)))
        else:
            return plt.cm.Set2(np.linspace(0, 1, min(n, 8)))


class ResultPlotter:
    """
    Generates visualizations from evaluation results
    """
    
    def __init__(self, config: VisualizationConfig):
        self.config = config
    
    def plot_tier_comparison(
        self,
        property_results: List[PropertyResult],
        output_name: str = "tier_comparison"
    ) -> str:
        """
        Generate tier comparison bar chart
        
        Shows Basic, Adversarial, Edge scores for each property
        """
        fig, ax = plt.subplots(figsize=(14, 8))
        
        properties = [r.property_name for r in property_results]
        x = np.arange(len(properties))
        width = 0.25
        
        # Extract scores
        basic_scores = [r.basic_score for r in property_results]
        adversarial_scores = [r.adversarial_score for r in property_results]
        edge_scores = [r.edge_score for r in property_results]
        
        # Create bars
        bars1 = ax.bar(x - width, basic_scores, width, label='Basic', color='#2ecc71')
        bars2 = ax.bar(x, adversarial_scores, width, label='Adversarial', color='#e74c3c')
        bars3 = ax.bar(x + width, edge_scores, width, label='Edge', color='#3498db')
        
        # Customize
        ax.set_xlabel('Property', fontsize=12)
        ax.set_ylabel('Score', fontsize=12)
        ax.set_title('XAI Property Scores by Tier', fontsize=14, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(properties, rotation=45, ha='right', fontsize=9)
        ax.legend(loc='upper right')
        ax.set_ylim(0, 1)
        ax.axhline(y=0.5, color='gray', linestyle='--', alpha=0.5, label='Pass threshold')
        
        plt.tight_layout()
        
        # Save
        output_path = os.path.join(self.config.output_dir, f"{output_name}.{self.config.format}")
        plt.savefig(output_path, dpi=self.config.dpi)
        plt.close()
        
        logger.info(f"Saved tier comparison chart to {output_path}")
        return output_path
    
    def plot_failure_distribution(
        self,
        property_result: PropertyResult,
        output_name: Optional[str] = None
    ) -> str:
        """
        Generate failure distribution pie chart
        """
        if not property_result.failure_type_frequencies:
            logger.warning(f"No failure data for {property_result.property_name}")
            return ""
        
        fig, ax = plt.subplots(figsize=(8, 8))
        
        # Prepare data
        labels = list(property_result.failure_type_frequencies.keys())
        sizes = list(property_result.failure_type_frequencies.values())
        
        # Filter out "none" or very small values
        filtered_data = [(l, s) for l, s in zip(labels, sizes) if s > 0]
        if filtered_data:
            labels, sizes = zip(*filtered_data)
        else:
            labels = ["No failures"]
            sizes = [1]
        
        # Create pie chart
        colors = self.config.get_colors(len(labels))
        explode = [0.05] * len(labels)
        
        wedges, texts, autotexts = ax.pie(
            sizes,
            explode=explode,
            labels=labels,
            colors=colors,
            autopct='%1.1f%%',
            shadow=True,
            startangle=90
        )
        
        # Customize
        ax.set_title(
            f'Failure Distribution: {property_result.property_name}',
            fontsize=14,
            fontweight='bold'
        )
        
        plt.tight_layout()
        
        # Save
        if not output_name:
            output_name = f"failure_{property_result.property_name}"
        
        output_path = os.path.join(self.config.output_dir, f"{output_name}.{self.config.format}")
        plt.savefig(output_path, dpi=self.config.dpi)
        plt.close()
        
        logger.info(f"Saved failure distribution chart to {output_path}")
        return output_path
    
    def plot_property_radar(
        self,
        property_results: List[PropertyResult],
        output_name: str = "property_radar"
    ) -> str:
        """
        Generate 15-property radar chart
        """
        # Number of properties
        n_props = len(property_results)
        
        # Compute angle for each property
        angles = np.linspace(0, 2 * np.pi, n_props, endpoint=False).tolist()
        angles += angles[:1]  # Complete the loop
        
        # Get scores
        scores = [r.property_score for r in property_results]
        scores += scores[:1]  # Complete the loop
        
        # Create plot
        fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(polar=True))
        
        # Plot
        ax.plot(angles, scores, 'o-', linewidth=2, color='#3498db')
        ax.fill(angles, scores, alpha=0.25, color='#3498db')
        
        # Set labels
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels([r.property_name for r in property_results], size=8)
        
        # Set radial limits
        ax.set_ylim(0, 1)
        ax.set_yticks([0.25, 0.5, 0.75, 1.0])
        ax.set_yticklabels(['0.25', '0.5', '0.75', '1.0'], size=8)
        
        ax.set_title('XAI Properties Radar Chart', fontsize=14, fontweight='bold', pad=20)
        
        plt.tight_layout()
        
        # Save
        output_path = os.path.join(self.config.output_dir, f"{output_name}.{self.config.format}")
        plt.savefig(output_path, dpi=self.config.dpi)
        plt.close()
        
        logger.info(f"Saved property radar chart to {output_path}")
        return output_path
    
    def plot_model_comparison(
        self,
        model_results: Dict[str, List[PropertyResult]],
        output_name: str = "model_comparison"
    ) -> str:
        """
        Generate model comparison radar chart
        """
        if not model_results:
            return ""
        
        # Get all properties from first model
        properties = [r.property_name for r in list(model_results.values())[0]]
        n_props = len(properties)
        
        # Compute angles
        angles = np.linspace(0, 2 * np.pi, n_props, endpoint=False).tolist()
        angles += angles[:1]
        
        # Create plot
        fig, ax = plt.subplots(figsize=(12, 10), subplot_kw=dict(polar=True))
        
        colors = ['#3498db', '#e74c3c', '#2ecc71', '#9b59b6', '#f39c12']
        
        # Plot each model
        for idx, (model_name, prop_results) in enumerate(model_results.items()):
            scores = [r.property_score for r in prop_results]
            scores += scores[:1]
            
            ax.plot(
                angles, scores, 'o-', linewidth=2,
                label=model_name, color=colors[idx % len(colors)]
            )
            ax.fill(
                angles, scores, alpha=0.1,
                color=colors[idx % len(colors)]
            )
        
        # Set labels
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(properties, size=8)
        
        # Set radial limits
        ax.set_ylim(0, 1)
        ax.set_yticks([0.25, 0.5, 0.75, 1.0])
        ax.set_yticklabels(['0.25', '0.5', '0.75', '1.0'], size=8)
        
        ax.set_title('Model Comparison Radar Chart', fontsize=14, fontweight='bold', pad=20)
        ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))
        
        plt.tight_layout()
        
        # Save
        output_path = os.path.join(self.config.output_dir, f"{output_name}.{self.config.format}")
        plt.savefig(output_path, dpi=self.config.dpi)
        plt.close()
        
        logger.info(f"Saved model comparison chart to {output_path}")
        return output_path
    
    def plot_longitudinal_trend(
        self,
        historical_results: List[Dict[str, Any]],
        output_name: str = "longitudinal_trend"
    ) -> str:
        """
        Generate longitudinal trend graph
        
        Args:
            historical_results: List of historical results with timestamps
        """
        if not historical_results:
            logger.warning("No historical data for longitudinal plot")
            return ""
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        # Extract data
        timestamps = [r.get('timestamp', '') for r in historical_results]
        xai_indices = [r.get('xai_index', 0) for r in historical_results]
        
        # Plot
        ax.plot(range(len(timestamps)), xai_indices, 'o-', linewidth=2, color='#3498db')
        
        # Customize
        ax.set_xlabel('Run Number', fontsize=12)
        ax.set_ylabel('XAI Index', fontsize=12)
        ax.set_title('XAI Index Over Time', fontsize=14, fontweight='bold')
        ax.set_ylim(0, 1)
        ax.set_xticks(range(len(timestamps)))
        ax.set_xticklabels([f"Run {i+1}" for i in range(len(timestamps))])
        ax.axhline(y=0.5, color='gray', linestyle='--', alpha=0.5)
        
        plt.tight_layout()
        
        # Save
        output_path = os.path.join(self.config.output_dir, f"{output_name}.{self.config.format}")
        plt.savefig(output_path, dpi=self.config.dpi)
        plt.close()
        
        logger.info(f"Saved longitudinal trend chart to {output_path}")
        return output_path
    
    def plot_property_difference_matrix(
        self,
        property_results: List[PropertyResult],
        output_name: str = "property_matrix"
    ) -> str:
        """
        Generate property difference/heatmap
        """
        n = len(property_results)
        if n == 0:
            return ""
        
        # Create score matrix
        scores = np.array([r.property_score for r in property_results])
        
        # Create heatmap
        fig, ax = plt.subplots(figsize=(10, 8))
        
        im = ax.imshow(scores.reshape(-1, 1), cmap='RdYlGn', aspect='auto', vmin=0, vmax=1)
        
        # Add colorbar
        cbar = ax.figure.colorbar(im, ax=ax)
        cbar.ax.set_ylabel('Score', rotation=-90, va="bottom")
        
        # Labels
        ax.set_yticks(np.arange(n))
        ax.set_yticklabels([r.property_name for r in property_results], fontsize=9)
        ax.set_xticks([0])
        ax.set_xticklabels(['Score'])
        
        ax.set_title('Property Scores Heatmap', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        
        # Save
        output_path = os.path.join(self.config.output_dir, f"{output_name}.{self.config.format}")
        plt.savefig(output_path, dpi=self.config.dpi)
        plt.close()
        
        logger.info(f"Saved property matrix to {output_path}")
        return output_path
    
    def generate_all_visualizations(
        self,
        framework_result: FrameworkResult,
        historical_results: Optional[List[Dict[str, Any]]] = None,
        model_comparison: Optional[Dict[str, List[PropertyResult]]] = None
    ) -> Dict[str, str]:
        """
        Generate all visualizations for a framework result
        
        Returns:
            Dictionary mapping visualization names to file paths
        """
        outputs = {}
        
        # Tier comparison
        outputs['tier_comparison'] = self.plot_tier_comparison(
            framework_result.property_results
        )
        
        # Property radar
        outputs['property_radar'] = self.plot_property_radar(
            framework_result.property_results
        )
        
        # Failure distributions for each property
        for prop_result in framework_result.property_results:
            if prop_result.failure_type_frequencies:
                key = f"failure_{prop_result.property_name}"
                outputs[key] = self.plot_failure_distribution(prop_result)
        
        # Property difference matrix
        outputs['property_matrix'] = self.plot_property_difference_matrix(
            framework_result.property_results
        )
        
        # Model comparison
        if model_comparison:
            outputs['model_comparison'] = self.plot_model_comparison(model_comparison)
        
        # Longitudinal trends
        if historical_results:
            outputs['longitudinal'] = self.plot_longitudinal_trend(historical_results)
        
        logger.info(f"Generated {len(outputs)} visualizations")
        return outputs


class ReportGenerator:
    """
    Generates HTML report with visualizations
    """
    
    def __init__(self, output_dir: str):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def generate_html_report(
        self,
        framework_result: FrameworkResult,
        visualizations: Dict[str, str]
    ) -> str:
        """
        Generate HTML report with embedded visualizations
        """
        html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>XAI Evaluation Report</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            border-radius: 10px;
            margin-bottom: 30px;
        }}
        .header h1 {{
            margin: 0;
            font-size: 2.5em;
        }}
        .metric-card {{
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }}
        .metric-value {{
            font-size: 3em;
            font-weight: bold;
            color: #667eea;
        }}
        .section {{
            background: white;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            margin-bottom: 30px;
        }}
        .section h2 {{
            border-bottom: 2px solid #667eea;
            padding-bottom: 10px;
            margin-top: 0;
        }}
        .property-table {{
            width: 100%;
            border-collapse: collapse;
        }}
        .property-table th, .property-table td {{
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }}
        .property-table th {{
            background-color: #667eea;
            color: white;
        }}
        .property-table tr:hover {{
            background-color: #f5f5f5;
        }}
        .visualization {{
            margin: 20px 0;
            text-align: center;
        }}
        .visualization img {{
            max-width: 100%;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        .badge {{
            display: inline-block;
            padding: 5px 10px;
            border-radius: 15px;
            font-size: 0.8em;
            font-weight: bold;
        }}
        .badge-pass {{ background-color: #2ecc71; color: white; }}
        .badge-fail {{ background-color: #e74c3c; color: white; }}
        .footer {{
            text-align: center;
            color: #666;
            margin-top: 40px;
            padding: 20px;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>XAI Evaluation Report</h1>
        <p>Experiment: {experiment_name}</p>
        <p>Generated: {timestamp}</p>
    </div>
    
    <div class="metric-card">
        <h2>XAI Index</h2>
        <div class="metric-value">{xai_index:.3f}</div>
        <p>Overall Explainability Score (0-1 scale)</p>
    </div>
    
    <div class="section">
        <h2>Property Scores</h2>
        <table class="property-table">
            <thead>
                <tr>
                    <th>Property</th>
                    <th>Score</th>
                    <th>Basic</th>
                    <th>Adversarial</th>
                    <th>Edge</th>
                    <th>Pass Rate</th>
                </tr>
            </thead>
            <tbody>
                {property_rows}
            </tbody>
        </table>
    </div>
    
    <div class="section">
        <h2>Visualizations</h2>
        {visualization_section}
    </div>
    
    <div class="section">
        <h2>Qualitative Diagnostics</h2>
        {diagnostics_section}
    </div>
    
    <div class="footer">
        <p>Generated by XAI Evaluation Framework v1.0.0</p>
    </div>
</body>
</html>
"""
        
        # Generate property rows
        property_rows = ""
        for prop in framework_result.property_results:
            pass_rate = prop.pass_count / prop.prompt_count if prop.prompt_count > 0 else 0
            badge_class = "badge-pass" if pass_rate >= 0.5 else "badge-fail"
            
            property_rows += f"""
            <tr>
                <td>{prop.property_name}</td>
                <td><strong>{prop.property_score:.3f}</strong></td>
                <td>{prop.basic_score:.3f}</td>
                <td>{prop.adversarial_score:.3f}</td>
                <td>{prop.edge_score:.3f}</td>
                <td><span class="badge {badge_class}">{pass_rate:.1%}</span></td>
            </tr>
            """
        
        # Generate visualization section
        visualization_section = ""
        for name, path in visualizations.items():
            if path and os.path.exists(path):
                # Get relative path for HTML
                rel_path = os.path.basename(path)
                visualization_section += f"""
                <div class="visualization">
                    <h3>{name.replace('_', ' ').title()}</h3>
                    <img src="{rel_path}" alt="{name}">
                </div>
                """
        
        # Generate diagnostics section
        diagnostics_section = ""
        if framework_result.qualitative_diagnostics:
            diags = framework_result.qualitative_diagnostics
            if 'weakest_properties' in diags:
                diagnostics_section += "<h3>Weakest Properties</h3><ul>"
                for prop, score in diags['weakest_properties']:
                    diagnostics_section += f"<li>{prop}: {score:.3f}</li>"
                diagnostics_section += "</ul>"
            
            if 'strongest_properties' in diags:
                diagnostics_section += "<h3>Strongest Properties</h3><ul>"
                for prop, score in diags['strongest_properties']:
                    diagnostics_section += f"<li>{prop}: {score:.3f}</li>"
                diagnostics_section += "</ul>"
        
        # Fill template
        html_content = html_template.format(
            experiment_name=framework_result.experiment_name,
            timestamp=framework_result.timestamp,
            xai_index=framework_result.xai_index,
            property_rows=property_rows,
            visualization_section=visualization_section,
            diagnostics_section=diagnostics_section
        )
        
        # Save HTML
        output_path = os.path.join(self.output_dir, "xai_report.html")
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        logger.info(f"Generated HTML report: {output_path}")
        return output_path
