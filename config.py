from dataclasses import dataclass

@dataclass
class Fee_type:
    percent: float
    fixed: int
    description: str