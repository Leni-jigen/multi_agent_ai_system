import uuid
from typing import List, Dict
from memory import Memory
from llm import call_llm

class Agent:
    def __init__(self, name: str, role: str, memory: Memory):
        self.name = name
        self.role = role
        self.memory = memory

    def act(self, input_data):
        raise NotImplementedError

class RequirementAnalyst(Agent):
    def act(self, requirement: str) -> Dict:
        prompt = f"Analyze requirement: {requirement}"
        result = call_llm(prompt)

        output = {
            "summary": result,
            "keywords": requirement.split()[:5],
        }
        self.memory.add({"analysis": output})
        return output

class ClarificationAgent(Agent):
    def act(self, analysis: Dict) -> List[str]:
        prompt = f"Generate clarification questions for: {analysis}"
        call_llm(prompt)

        questions = [
            "What is user scale?",
            "Latency requirements?",
            "Deployment environment?"
        ]
        self.memory.add({"questions": questions})
        return questions

class TaskDecomposer(Agent):
    def act(self, requirement: str) -> List[Dict]:
        prompt = f"Decompose tasks for: {requirement}"
        call_llm(prompt)

        tasks = [
            "Requirement parsing",
            "Intent recognition",
            "Entity extraction",
            "Task graph generation",
            "Execution orchestration"
        ]

        structured = [
            {
                "id": str(uuid.uuid4()),
                "task": t,
                "priority": i + 1
            }
            for i, t in enumerate(tasks)
        ]

        self.memory.add({"tasks": structured})
        return structured

class PlannerAgent(Agent):
    def act(self, tasks: List[Dict]) -> Dict:
        dependencies = {}

        for i, t in enumerate(tasks):
            dependencies[t["id"]] = tasks[i-1]["id"] if i > 0 else None

        plan = {
            "execution_order": tasks,
            "dependencies": dependencies
        }

        self.memory.add({"plan": plan})
        return plan

class MultiAgentSystem:
    def __init__(self):
        self.memory = Memory()

        self.analyst = RequirementAnalyst("Agent-A", "Analyst", self.memory)
        self.clarifier = ClarificationAgent("Agent-B", "Clarifier", self.memory)
        self.decomposer = TaskDecomposer("Agent-C", "Decomposer", self.memory)
        self.planner = PlannerAgent("Agent-D", "Planner", self.memory)

    def run(self, requirement: str) -> Dict:
        analysis = self.analyst.act(requirement)
        questions = self.clarifier.act(analysis)
        tasks = self.decomposer.act(requirement)
        plan = self.planner.act(tasks)

        return {
            "analysis": analysis,
            "clarifications": questions,
            "tasks": tasks,
            "plan": plan,
            "memory": self.memory.storage
        }
