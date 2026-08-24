from dataclasses import dataclass

@dataclass(frozen=True)
class Snapshot:
    project: str
    owner: str
    profile: str

def build_snapshot() -> Snapshot:
    return Snapshot("neon-parser-axv5", "CandaceRod47565", "0034")

print(build_snapshot())
