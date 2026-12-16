# Repository-local skill discovery

The canonical skills live in ../skills/. This directory exposes them through .agents/skills for harnesses that discover repository-local skills from that path. A symlink avoids duplicate skill copies.

Consumer workspaces receive a copy by default through scripts/aldc.py. See docs/workspace-bootstrap.md and docs/harness-adapters.md.
