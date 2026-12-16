#!/usr/bin/env python3
"""Install ALDC skills and prepare a project workspace (stdlib only)."""
from __future__ import annotations
import argparse, json, shutil, sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
def version():
    p = ROOT / "VERSION"
    return p.read_text(encoding="utf-8").strip() if p.exists() else "0.1.0"

def install_skills(workspace: Path, mode="copy", overwrite=False):
    target = workspace / ".agents" / "skills"
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.is_symlink():
        if target.resolve() == SKILLS.resolve(): return ["already linked"]
        raise RuntimeError(f"Refusing to replace existing symlink: {target}")
    if target.exists() and not target.is_dir(): raise RuntimeError(f"Not a directory: {target}")
    if mode == "symlink":
        if target.exists() and any(target.iterdir()): raise RuntimeError(f"Refusing to replace non-empty directory: {target}")
        if target.exists(): target.rmdir()
        target.symlink_to(SKILLS.resolve(), target_is_directory=True)
        return ["created symlink"]
    target.mkdir(parents=True, exist_ok=True)
    changed=[]
    for src in sorted(SKILLS.rglob("*")):
        rel=src.relative_to(SKILLS); dst=target/rel
        if src.is_dir(): dst.mkdir(parents=True, exist_ok=True); continue
        if dst.exists() and not overwrite: continue
        dst.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(src,dst); changed.append(rel.as_posix())
    return changed

def agents():
    return """# Workspace agent instructions
These rules are harness-neutral. The human owns product decisions, architecture acceptance, risk acceptance, release and merge.
- Do not infer approval from prompts, skills, tests or prior conversation.
- Do not access production or use production credentials.
- Do not install dependencies, expand permissions, access network services, run migrations, deploy, publish or merge without explicit authorization for that action.
Before work: inspect repository state, instructions, tests and uncommitted changes; read docs/project-profile.md; treat TBD/unclassified as unknown; select the smallest applicable workflow; load only relevant skills from .agents/skills/.
Preserve existing files and user changes. Stop and ask when missing information changes domain, security, compatibility or public behavior. Separate exploration from delivery. Human review is required before merge or release.
"""

def integration_addendum():
    return """# ALDC workspace integration addendum

This file is generated separately so existing AGENTS.md instructions are never overwritten.
Review it and merge the applicable rules into the workspace's AGENTS.md when adopting ALDC.

- Load only relevant procedures from .agents/skills/<skill-name>/SKILL.md.
- Treat metadata.invocation (explicit/implicit) as portable guidance; map it to the harness's native controls.
- Read docs/project-profile.md and keep unknown facts marked TBD/unclassified.
- Keep human approval for architecture, dependencies, permissions, migrations, release and merge.
- Enforce tool permissions and approvals in the runtime, outside the model. Prompts and skills do not enforce security.
- Do not put credentials or secrets in aldc.config.toml.
"""

def profile(name):
    return f"""# Project profile — {name}
> Initial state: unclassified. Record facts from evidence; do not infer stack or architecture.
## Identity
- Name: {name}
- Product owner: TBD
- Technical owner: TBD
- Mode: undecided (delivery | exploration)
- Criticality: unclassified
## Problem and domain
- Problem/outcome:
- Users/actors:
- Domain concepts and invariants:
- Sensitive data and trust boundaries:
## Technical baseline
- Languages/frameworks/data stores/runtime: undecided
- Repository topology and architecture: undecided
- External dependencies and licenses:
## Contracts and decisions
- Public contracts:
- ADRs:
## Canonical commands
| Purpose | Command | Verified |
|---|---|---|
| Setup | TBD | no |
| Test | TBD | no |
| Lint/format | TBD | no |
| Typecheck/build | TBD | no |
| Security | TBD | no |
## Environments and operations
- Local/sandbox/CI/staging/production:
- Secrets strategy:
- Logs/metrics/alerts:
- Backup/retention/rollback:
## Agent configuration
- Harness: unconfigured
- Model provider/model: unconfigured
- Tool permissions: deny by default; grant per task
- Human approval required for architecture, dependencies, permissions, migrations, release and merge.
"""

def config(skills_mode="copy"):
    return f"""# Metadata only; never put credentials here.
schema_version = 1
library_version = "{version()}"
harness = "unconfigured"
model_provider = "unconfigured"
model = "unconfigured"
skills_path = ".agents/skills"
skill_install_mode = "{skills_mode}"
tool_policy = "deny-by-default"
human_approval = ["architecture", "dependencies", "permissions", "migrations", "release", "merge"]
"""

def ensure(path, content, overwrite=False):
    if path.exists() and not overwrite: return "preserved"
    existed=path.exists(); path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(content,encoding="utf-8")
    return "written" if existed else "created"

def bootstrap(workspace, mode, skills_mode, overwrite):
    workspace.mkdir(parents=True,exist_ok=True)
    if mode=="empty" and any(workspace.iterdir()): raise RuntimeError("Workspace is not empty; use --mode existing.")
    out={}
    out["AGENTS.md"]=ensure(workspace/"AGENTS.md",agents(),overwrite)
    out["docs/project-profile.md"]=ensure(workspace/"docs/project-profile.md",profile(workspace.name),overwrite)
    out["aldc.config.toml"]=ensure(workspace/"aldc.config.toml",config(skills_mode),overwrite)
    out[".agents/skills"]=install_skills(workspace,skills_mode,overwrite)
    out[".aldc/AGENTS.addendum.md"]=ensure(workspace/".aldc/AGENTS.addendum.md",integration_addendum(),overwrite)
    manifest={"schema_version":1,"library":"ALDC","library_version":version(),"bootstrapped_at":datetime.now(timezone.utc).isoformat(),"workspace_mode":mode,"skills_install_mode":skills_mode,"human_approval_required":True}
    out[".aldc/bootstrap.json"]=ensure(workspace/".aldc/bootstrap.json",json.dumps(manifest,indent=2)+"\n",overwrite)
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest="command",required=True)
    init=sub.add_parser("init"); init.add_argument("workspace",type=Path); init.add_argument("--mode",choices=("empty","existing"),default="empty"); init.add_argument("--skills",choices=("copy","symlink"),default="copy"); init.add_argument("--overwrite",action="store_true")
    ins=sub.add_parser("install-skills"); ins.add_argument("workspace",type=Path); ins.add_argument("--mode",choices=("copy","symlink"),default="copy"); ins.add_argument("--overwrite",action="store_true")
    a=p.parse_args()
    try:
        w=a.workspace.expanduser().resolve()
        result=bootstrap(w,a.mode,a.skills,a.overwrite) if a.command=="init" else {"skills":install_skills(w,a.mode,a.overwrite)}
        print(json.dumps({"workspace":str(w),"result":result},indent=2,ensure_ascii=False)); return 0
    except (OSError,RuntimeError) as e:
        print(f"ALDC: {e}",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
