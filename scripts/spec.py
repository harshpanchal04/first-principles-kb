"""Output contract shared by 03_plan.py (prompts) and 04_verify.py (checks)."""
from typing import Dict, List

SCHEMA_SECTIONS: Dict[str, List[str]] = {
    "A": ["Core Problem", "Invariants & Constraints", "Exact Mechanism/Architecture",
          "Failure Interleavings", "Boundary Conditions", "Actionable Diagnostics"],
    "B": ["Central Distinction Drawn", "Axioms/Assumptions",
          "Argument Chain (Premise -> Proof/Evidence -> Conclusion)",
          "What Conventional Wisdom Misreads", "Where the Model Breaks"],
    "C": ["What Happens On Screen", "Claim Demonstrated", "Visual Gaps Requiring Direct Viewing",
          "Transferable Design Principle"],
}
SCHEMA_GUIDE: Dict[str, Dict[str, str]] = {
    "A": {
        "Core Problem": "The concrete problem and why the naive approach fails. Name real systems, numbers, bugs.",
        "Invariants & Constraints": "What must always hold, and the constraints (hardware, protocol, cost) that force the design.",
        "Exact Mechanism/Architecture": "Step-by-step mechanism: data structures, algorithms, message flow, equations. Be exact, not general.",
        "Failure Interleavings": "Specific orderings or conditions under which it breaks, and what the talk says happens.",
        "Boundary Conditions": "Where the approach stops working or flips, with the speaker's numbers or limits.",
        "Actionable Diagnostics": "What an engineer can check or measure to tell whether the problem is present.",
    },
    "B": {
        "Central Distinction Drawn": "The one distinction the talk turns on, stated precisely.",
        "Axioms/Assumptions": "Premises the argument takes as given, including unstated ones you can name.",
        "Argument Chain (Premise -> Proof/Evidence -> Conclusion)": "Numbered chain. Each step: premise, the evidence or proof offered, the conclusion.",
        "What Conventional Wisdom Misreads": "The common belief the talk attacks and the specific misreading.",
        "Where the Model Breaks": "Cases the argument does not cover. Mark speaker admissions as Speaker Claim and your own as Extractor Note.",
    },
    "C": {
        "What Happens On Screen": "From transcript cues only (what the speaker says they show, type, drag, click). Do not invent visuals.",
        "Claim Demonstrated": "The claim the demo is meant to prove and how the demo supports it.",
        "Visual Gaps Requiring Direct Viewing": "Timestamped spots where the transcript alone cannot convey the point. Each needs a [MM:SS] anchor.",
        "Transferable Design Principle": "The principle that transfers to other work, with its boundary.",
    },
}
COMMON_T12 = ["Provenance", "Timestamped Evidence Ledger", "Failure Modes & Boundary Conditions"]
T3_SECTIONS = ["Provenance", "Thesis", "Mechanisms", "Tags", "Promotion Criteria"]

PROVENANCE_FIELDS = ["Talk ID", "Speaker", "Verified URL", "Duration", "Caption Type", "Visual Flag", "Model ID"]
NOT_ESTABLISHED = "Not established by this source"

MIN_WORDS = {1: 450, 2: 300, 3: 120}
MAX_WORDS_T3 = 400
LEDGER_RANGE = (5, 10)
QUESTION_COUNTS = {1: (5, 7), 2: (3, 3)}
QUESTION_TYPES = ["recall", "mechanism", "boundary", "diagnostic", "contrast", "applied"]
DIFFICULTIES = ["easy", "medium", "hard"]
CITED_RATIO_MIN = 0.7
SPEAKER_CLAIM_MIN = {1: 3, 2: 2}
LEDGER_WINDOW = (-15.0, 100.0)

DEEP_MODEL = "claude-sonnet-5-5"
FAST_MODEL = "claude-haiku-5-5"

# Tier 1 perceptual card format (v2)
T1_SECTIONS = ["Visual Map (Parts -> Connections -> Pattern)", "Core Mechanics & Invariants",
               "Failure Modes, Incentives & Boundary Conditions", "See the Matrix (3 Questions to Ask in the Wild)"]
T1_HEADER_FIELDS = ["Speaker", "Duration", "URL", "Captions", "Visual Dependency", "Schema", "System Regime"]
REGIMES = ["Clear", "Complicated", "Complex", "Chaotic", "Multi-regime"]
INVERSION_HEADERS = ["Conventional Assumption", "First-Principles Reality", "Concrete Story / Proof Anchor"]
INVERSION_ROWS = (3, 5)
T1_CITED_RATIO_MIN = 0.85
MERMAID_TYPES = ["flowchart", "graph", "sequenceDiagram", "stateDiagram-v2", "stateDiagram", "classDiagram",
                 "timeline", "journey"]

# Pillar chapters and synthesis documents
PILLAR_SECTIONS = ["Pillar System Map", "Prerequisites & Learning Objectives",
                   "Bedrock Axioms & Progressive Mental Architecture",
                   "Genuine Tensions, Regime Boundaries & Broken Binaries", "Worked Example + Counterexample",
                   "Prediction & Applied Drills"]
PILLAR_MIN_WORDS = 900
PILLAR_MIN_CITATIONS = 10
PILLAR_DRILLS = (5, 7)
PRINCIPLE_LABELS = ["Statement", "Mechanism", "Evidence", "Story anchor", "Boundary condition", "Diagnostic question"]
HYPOTHESIS_LABELS = ["Label", "Shared mechanism", "Critical differences", "Breakdown point", "Citations"]
