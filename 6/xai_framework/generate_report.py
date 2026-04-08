"""
Generate HTML Report with Charts from Quick Test Results
"""
import json
import os
from datetime import datetime

# Read the quick test results
result_file = "data/output/quick_test_20260304_012422.json"
with open(result_file, 'r') as f:
    data = json.load(f)

property_results = data.get('property_results', [])

# Extract data for charts
properties = []
scores = []
statuses = []

for prop in property_results:
    name = prop.get('property_name', 'Unknown')
    score = prop.get('property_score', 0)
    properties.append(name)
    scores.append(round(score, 3))
    statuses.append("PASS" if score >= 0.5 else "FAIL")

# Generate HTML
html = f"""<!DOCTYPE html>
<html>
<head>
    <title>XAI Evaluation Report</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }}
        .container {{ max-width: 1000px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        h1 {{ color: #333; border-bottom: 3px solid #4CAF50; padding-bottom: 10px; }}
        .xai-index {{ font-size: 48px; font-weight: bold; color: #4CAF50; text-align: center; padding: 20px; }}
        .xai-label {{ text-align: center; font-size: 18px; color: #666; }}
        .chart-container {{ margin: 30px 0; }}
        table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
        th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }}
        th {{ background-color: #4CAF50; color: white; }}
        .pass {{ color: green; font-weight: bold; }}
        .fail {{ color: red; font-weight: bold; }}
        .summary {{ background: #f9f9f9; padding: 20px; border-radius: 8px; margin: 20px 0; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>📊 XAI Evaluation Report</h1>
        <p><strong>Model:</strong> {data.get('property_results', [{}])[0].get('model_name', 'N/A')}</p>
        <p><strong>Date:</strong> {data.get('timestamp', 'N/A')}</p>
        
        <div class="summary">
            <div class="xai-label">XAI Index Score</div>
            <div class="xai-index">{data.get('xai_index', 0):.3f}</div>
            <p style="text-align:center">Out of 1.0 (Higher = Better XAI)</p>
        </div>
        
        <div class="chart-container">
            <canvas id="scoresChart" height="100"></canvas>
        </div>
        
        <h2>📋 Property Details</h2>
        <table>
            <tr>
                <th>Property</th>
                <th>Score</th>
                <th>Status</th>
            </tr>
"""

for i, prop in enumerate(property_results):
    name = prop.get('property_name', 'Unknown')
    score = prop.get('property_score', 0)
    status_class = "pass" if score >= 0.5 else "fail"
    status = "PASS" if score >= 0.5 else "FAIL"
    html += f"""
            <tr>
                <td>{name}</td>
                <td>{score:.3f}</td>
                <td class="{status_class}">{status}</td>
            </tr>
"""

html += """
        </table>
        
        <h2>📈 Score Distribution</h2>
        <div class="chart-container">
            <canvas id="pieChart"></canvas>
        </div>
    </div>
    
    <script>
        // Bar Chart
        new Chart(document.getElementById('scoresChart'), {
            type: 'bar',
            data: {
                labels: """ + str(properties) + """,
                datasets: [{
                    label: 'Property Score',
                    data: """ + str(scores) + """,
                    backgroundColor: 'rgba(76, 175, 80, 0.7)',
                    borderColor: 'rgba(76, 175, 80, 1)',
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                scales: {
                    y: { beginAtZero: true, max: 1 }
                }
            }
        });
        
        // Pie Chart
        const passCount = """ + str(sum(1 for s in scores if s >= 0.5)) + """;
        const failCount = """ + str(sum(1 for s in scores if s < 0.5)) + """;
        
        new Chart(document.getElementById('pieChart'), {
            type: 'pie',
            data: {
                labels: ['Pass', 'Fail'],
                datasets: [{
                    data: [passCount, failCount],
                    backgroundColor: ['#4CAF50', '#f44336']
                }]
            }
        });
    </script>
</body>
</html>
"""

# Save HTML
output_path = "data/output/xai_report.html"
with open(output_path, 'w') as f:
    f.write(html)

print(f"✅ Report generated: {output_path}")
print(f"\n📊 Summary:")
print(f"   XAI Index: {data.get('xai_index', 0):.3f}")
print(f"   Properties Tested: {len(property_results)}")
print(f"   Passed: {sum(1 for s in scores if s >= 0.5)}")
print(f"   Failed: {sum(1 for s in scores if s < 0.5)}")
