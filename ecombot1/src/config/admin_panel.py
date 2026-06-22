"""Admin observability panel utilities for displaying traces and costs."""

from typing import Any, Optional

from src.config.observability import CostTracker


class ObservabilityPanel:
    """Admin panel for viewing session traces, costs, and eval results."""

    def __init__(self):
        self.sessions: dict[str, CostTracker] = {}

    def register_session(self, session_id: str, cost_tracker: CostTracker) -> None:
        """Register a session for tracking."""
        self.sessions[session_id] = cost_tracker

    def get_session_summary(self, session_id: str) -> Optional[dict[str, Any]]:
        """Get cost summary for a specific session."""
        if session_id not in self.sessions:
            return None
        return self.sessions[session_id].get_summary()

    def get_all_sessions(self) -> list[dict[str, Any]]:
        """Get summaries for all tracked sessions."""
        return [tracker.get_summary() for tracker in self.sessions.values()]

    def get_aggregate_stats(self) -> dict[str, Any]:
        """Get aggregate statistics across all sessions."""
        if not self.sessions:
            return {
                "total_sessions": 0,
                "total_cost_usd": 0.0,
                "total_tokens": 0,
                "avg_cost_per_session": 0.0,
            }

        sessions = self.get_all_sessions()
        total_cost = sum(s["total_cost_usd"] for s in sessions)
        total_tokens = sum(s["total_input_tokens"] + s["total_output_tokens"] for s in sessions)
        num_sessions = len(sessions)

        return {
            "total_sessions": num_sessions,
            "total_cost_usd": round(total_cost, 4),
            "total_tokens": total_tokens,
            "avg_cost_per_session": round(total_cost / num_sessions if num_sessions > 0 else 0, 4),
            "sessions": sessions,
        }

    def render_html_dashboard(self) -> str:
        """Render an HTML dashboard of observability data."""
        stats = self.get_aggregate_stats()

        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>eComBot Observability Dashboard</title>
            <style>
                body {{ font-family: monospace; margin: 20px; background: #f5f5f5; }}
                .container {{ max-width: 1200px; margin: 0 auto; }}
                .header {{ background: #2c3e50; color: white; padding: 20px; border-radius: 4px; }}
                .stats {{ display: grid; grid-template-columns: 1fr 1fr 1fr 1fr; gap: 20px; margin: 20px 0; }}
                .stat-card {{ background: white; padding: 20px; border-radius: 4px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
                .stat-value {{ font-size: 28px; font-weight: bold; color: #3498db; }}
                .stat-label {{ color: #7f8c8d; font-size: 12px; margin-top: 8px; }}
                table {{ width: 100%; border-collapse: collapse; background: white; margin-top: 20px; border-radius: 4px; overflow: hidden; }}
                th {{ background: #34495e; color: white; padding: 12px; text-align: left; }}
                td {{ padding: 12px; border-bottom: 1px solid #ecf0f1; }}
                tr:hover {{ background: #f8f9fa; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>🤖 eComBot v10 — Observability Dashboard</h1>
                    <p>LangSmith Traces & Cost Analytics</p>
                </div>

                <div class="stats">
                    <div class="stat-card">
                        <div class="stat-value">{stats['total_sessions']}</div>
                        <div class="stat-label">Total Sessions</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">${stats['total_cost_usd']:.4f}</div>
                        <div class="stat-label">Total Cost (USD)</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">${stats['avg_cost_per_session']:.4f}</div>
                        <div class="stat-label">Avg Cost/Session</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">{stats['total_tokens']:,}</div>
                        <div class="stat-label">Total Tokens</div>
                    </div>
                </div>

                <h2>Session Details</h2>
                <table>
                    <thead>
                        <tr>
                            <th>Session ID</th>
                            <th>Duration (s)</th>
                            <th>Calls</th>
                            <th>Tokens</th>
                            <th>Cost (USD)</th>
                        </tr>
                    </thead>
                    <tbody>
        """

        for session in stats.get("sessions", []):
            html += f"""
                        <tr>
                            <td>{session['session_id']}</td>
                            <td>{session['duration_seconds']:.2f}</td>
                            <td>{session['num_calls']}</td>
                            <td>{session['total_input_tokens'] + session['total_output_tokens']}</td>
                            <td>${session['total_cost_usd']:.4f}</td>
                        </tr>
            """

        html += """
                    </tbody>
                </table>
            </div>
        </body>
        </html>
        """
        return html


# Global panel instance
_panel = ObservabilityPanel()


def get_panel() -> ObservabilityPanel:
    """Get the global observability panel."""
    return _panel
