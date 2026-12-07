# AGENTS.md

This is a practical open-source calculation toolkit for chemical engineers working in petrochemical and process industries.

## Purpose
Provide clear, documented pure functions for common calculations used by graduate engineers, plus optional Grok API commentary on results, assumptions, and safety considerations.

## Structure
- Core calculations live in `chemeng_toolkit/`.
- CLI entry point: `python -m chemeng_toolkit.cli`
- Keep functions pure where possible. Document units and assumptions explicitly.
- Grok calls are optional and isolated in `chemeng_toolkit/grok_helper.py`. Never hard-code API keys.
- Advanced design, operations, and process safety modules are preliminary and educational.
- Always document assumptions and include strong disclaimers on safety calculations.
