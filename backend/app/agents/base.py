from __future__ import annotations

import logging
from abc import ABC, abstractmethod
from typing import Any, Callable

from pydantic import BaseModel, Field

from app.communication.bus import MessageBus
from app.communication.messages import AgentMessage, DirectMessage, MessagePriority
from app.evaluation import EvaluationService, EvaluationSummary
from app.memory import AgentMemory, LongTermMemory, SharedMemory

logger = logging.getLogger(__name__)


class AgentSkill(BaseModel):
    id: str
    name: str
    description: str
    input_modes: list[str] = Field(default_factory=lambda: ["application/json"])
    output_modes: list[str] = Field(default_factory=lambda: ["application/json"])
    examples: list[str] = Field(default_factory=list)


class AgentCard(BaseModel):
    name: str
    description: str
    provider: dict
    version: str = "0.1.0"
    url: str = "/.well-known/agent-card.json"
    capabilities: dict = Field(default_factory=dict)
    skills: list[AgentSkill] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)


class AgentDecision(BaseModel):
    agent_name: str
    summary: str
    rationale: str
    confidence: float = 0.5
    requires_approval: bool = False
    payload: dict[str, Any] = Field(default_factory=dict)


class AgentExecutionResult(BaseModel):
    thought: dict[str, Any]
    decision: AgentDecision
    evaluation: EvaluationSummary
    reflection: str
    context_id: str


class BaseAgent(ABC):
    def __init__(
        self,
        *,
        name: str,
        description: str,
        system_prompt: str,
        personality: str,
        objectives: list[str],
        kpis: list[str],
        tools: dict[str, Callable[..., Any]],
        memory_access_rules: dict[str, str],
        communication_permissions: list[str],
        bus: MessageBus,
        memory: AgentMemory,
        shared_memory: SharedMemory,
        long_term_memory: LongTermMemory,
        evaluator: EvaluationService,
    ):
        self.name = name
        self.description = description
        self.system_prompt = system_prompt
        self.personality = personality
        self.objectives = objectives
        self.kpis = kpis
        self.tools = tools
        self.memory_access_rules = memory_access_rules
        self.communication_permissions = communication_permissions
        self.bus = bus
        self.memory = memory
        self.shared_memory = shared_memory
        self.long_term_memory = long_term_memory
        self.evaluator = evaluator
        self.bus.register_agent(self.name)

    @property
    def agent_card(self) -> AgentCard:
        return AgentCard(
            name=self.name,
            description=self.description,
            provider={"organization": "KiranaAI", "team": "backend"},
            capabilities={"streaming": True, "humanApproval": True},
            skills=[
                AgentSkill(
                    id=f"{self.name}-primary",
                    name=self.name.replace("_", " ").title(),
                    description=self.description,
                    examples=self.objectives[:2],
                )
            ],
            tags=self.kpis,
        )

    async def think(self, context: dict[str, Any]) -> dict[str, Any]:
        private_memory = await self.memory.get_snapshot()
        shared_snapshot = await self.shared_memory.snapshot("shared")
        long_term_hits = await self.long_term_memory.search(str(context), limit=3)
        thought = {
            "system_prompt": self.system_prompt,
            "personality": self.personality,
            "context": context,
            "private_memory": private_memory,
            "shared_memory": shared_snapshot,
            "retrieved_memories": long_term_hits,
        }
        logger.debug("%s thought generated", self.name)
        return thought

    @abstractmethod
    async def _decide(self, thought: dict[str, Any]) -> AgentDecision:
        raise NotImplementedError

    async def act(self, context: dict[str, Any]) -> AgentExecutionResult:
        thought = await self.think(context)
        decision = await self._decide(thought)
        reflection = await self.reflect(decision, thought)
        evaluation = await self.evaluate(decision, reflection, context)
        await self.learn(decision, evaluation, reflection, thought)
        return AgentExecutionResult(
            thought=thought,
            decision=decision,
            evaluation=evaluation,
            reflection=reflection,
            context_id=context.get("context_id", thought["context"].get("context_id", f"ctx-{self.name}")),
        )

    async def communicate(
        self,
        recipient: str,
        body: str,
        *,
        context_id: str,
        metadata: dict | None = None,
        priority: MessagePriority = MessagePriority.normal,
    ) -> AgentMessage:
        message = DirectMessage(
            sender=self.name,
            recipients=[recipient],
            body=body,
            context_id=context_id,
            metadata=metadata or {},
            priority=priority,
        )
        return await self.bus.publish(message)

    async def evaluate(self, decision: AgentDecision, reflection: str, context: dict[str, Any]) -> EvaluationSummary:
        payload = {
            "rationale": decision.rationale,
            "confidence": decision.confidence,
            "reflection": reflection,
            "participants": len(context.get("participants", [])) or 1,
            "messages_sent": int(bool(context.get("context_id"))) + len(context.get("participants", [])),
            "achieved": 1.0 if decision.payload else 0.5,
            "target": 1.0,
            "major_decision": decision.requires_approval,
        }
        return await self.evaluator.evaluate(self.name, payload, decision_id=context.get("decision_id"))

    async def reflect(self, decision: AgentDecision, thought: dict[str, Any]) -> str:
        risk = "approval" if decision.requires_approval else "execution"
        return f"{self.name} recommends {decision.summary}. Primary risk area: {risk}. Strengthen signal quality using {len(thought['retrieved_memories'])} retrieved memories."

    async def learn(self, decision: AgentDecision, evaluation: EvaluationSummary, reflection: str, thought: dict[str, Any]) -> None:
        episode = {
            "decision": decision.model_dump(),
            "evaluation": evaluation.model_dump(),
            "reflection": reflection,
            "context": thought["context"],
        }
        await self.memory.append_episode(episode)
        await self.memory.remember("last_decision", decision.model_dump())
        await self.shared_memory.append_event("shared", {"agent": self.name, "decision": decision.summary, "score": evaluation.total_score})
        await self.long_term_memory.add_document(reflection, {"agent": self.name, "score": evaluation.total_score})

    def as_langgraph_node(self):
        async def _node(state: dict[str, Any]) -> dict[str, Any]:
            result = await self.act(state)
            return {**state, self.name: result.model_dump(mode="json")}

        return _node
