# Architecture decisions

This folder records the architectural decisions that clarify the current ALDC/NAF boundary and the implementation direction.

- ADR-0003: NAF defines agent specification schemas; ALDC owns agent-specific values and canonical registry records.
- ADR-0004: Deep Agents is the ALDC engineering harness; LangGraph orchestrates ALDC workflows.
- ADR-0005: SLDC and agent lifecycle are specialized domains over one integrated ALDC core.
- ADR-0006: the initial executable domain core is dependency-free, Python-based, and stays under aldc/core/; persistence and interfaces remain separate decisions.

An accepted architectural direction does not imply implementation. See each ADR for scope and consequences.
