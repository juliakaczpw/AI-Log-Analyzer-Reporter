from pathlib import Path
from datetime import datetime
from jinja2 import Template
import plotly.graph_objects as go
from src.analyzer import AnalysisResult

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Log Analysis Report</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 900px; margin: 0 auto; padding: 2em; }
        h1 { color: #ff6600; }
        .metric { display: inline-block; margin: 1em; padding: 1em; background: #f5f5f5; border-radius: 8px; }
        .metric-value { font-size: 2em; font-weight: bold; color: #ff6600; }
        .ai-section { background: #fff8f0; padding: 1.5em; border-left: 4px solid #ff6600; margin: 2em 0; }
        table { border-collapse: collapse; width: 100%; }
        td, th { padding: 0.5em; border-bottom: 1px solid #ddd; text-align: left; }
    </style>
</head>
<body>
    <h1>Log Analysis Report</h1>
    <p>Generated: {{ generated_at }}</p>

    <div>
        <div class="metric">
            <div>Total entries</div>
            <div class="metric-value">{{ total_entries }}</div>
        </div>
        <div class="metric">
            <div>Errors</div>
            <div class="metric-value">{{ error_count }}</div>
        </div>
        <div class="metric">
            <div>Error rate</div>
            <div class="metric-value">{{ error_rate }}</div>
        </div>
    </div>

    <h2>Distribution by hour</h2>
    {{ hourly_chart }}

    <h2>Top errors</h2>
    <table>
        <tr><th>Count</th><th>Error pattern</th></tr>
        {% for msg, count in top_errors %}
        <tr><td>{{ count }}</td><td><code>{{ msg }}</code></td></tr>
        {% endfor %}
    </table>

    <div class="ai-section">
        <h2>AI Analysis</h2>
        <pre>{{ ai_summary }}</pre>
    </div>
</body>
</html>
"""


class HtmlReporter:
    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

    def generate(self, analysis: AnalysisResult, ai_summary: str) -> Path:
        chart_html = self._render_hourly_chart(analysis.by_hour)

        template = Template(HTML_TEMPLATE)
        html = template.render(
            generated_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            total_entries=analysis.total_entries,
            error_count=analysis.by_level.get("ERROR", 0),
            error_rate=f"{analysis.error_rate:.2%}",
            top_errors=analysis.top_errors,
            ai_summary=ai_summary,
            hourly_chart=chart_html,
        )

        report_path = self.output_dir / "report.html"
        report_path.write_text(html, encoding="utf-8")
        return report_path

    def _render_hourly_chart(self, by_hour: dict) -> str:
        hours = sorted(by_hour.keys())
        counts = [by_hour[h] for h in hours]

        fig = go.Figure(
            data=[go.Bar(x=hours, y=counts, marker_color="#ff6600")],
            layout=go.Layout(
                title="Log distribution by hour",
                xaxis_title="Hour",
                yaxis_title="Log entries",
                height=400,
            )
        )

        return fig.to_html(full_html=False, include_plotlyjs="cdn")