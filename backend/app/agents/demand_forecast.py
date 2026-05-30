from __future__ import annotations

from app.agents.base import AgentDecision, BaseAgent
from app.tools.pos import moving_average_forecast


class DemandForecastAgent(BaseAgent):
    async def _decide(self, thought: dict) -> AgentDecision:
        context = thought["context"]
        sales_history = context.get("sales_history", [])
        weather_signal = context.get("weather", {}).get("demand_factor", 1.0)
        baseline = moving_average_forecast(sales_history) or float(context.get("baseline_forecast", 10.0))
        forecast_units = round(baseline * weather_signal, 2)
        return AgentDecision(
            agent_name=self.name,
            summary=f"Forecast demand at {forecast_units} units/day",
            rationale="Combined recent POS moving average with weather-adjusted demand factor.",
            confidence=0.74,
            payload={"forecast_units": forecast_units, "weather_factor": weather_signal},
        )
