"""Local MCP tools for historical documentary planning.

This server creates planning material only. It does not independently verify
historical claims, generate video, browse the web, or upload/publish content.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("hismindset-cinematic")


def _clean(value: str, limit: int = 12000) -> str:
    value = (value or "").strip()
    if len(value) > limit:
        raise ValueError(f"Input too long (maximum {limit} characters).")
    return value


@mcp.tool()
def create_episode_blueprint(
    topic: str,
    period_and_location: str,
    target_minutes: int = 15,
    audience: str = "general history audience",
    narrative_angle: str = "ordinary people's daily life",
) -> str:
    """Create a historically responsible documentary episode blueprint."""
    topic = _clean(topic, 500)
    place = _clean(period_and_location, 500)
    angle = _clean(narrative_angle, 500)
    if not topic or not place:
        return "Please provide both a topic and a specific period/location."
    if not 1 <= target_minutes <= 120:
        return "target_minutes must be between 1 and 120."
    sections = [
        ("Cold open", 0.07, "A concrete moment that introduces the central question."),
        ("Context", 0.13, "Establish date, place, social structure and what is known."),
        ("Daily life", 0.30, "Work, food, housing, clothing, family and routine."),
        ("Wider world", 0.20, "Class, institutions, technology, beliefs and constraints."),
        ("Human story", 0.20, "A carefully labelled composite/reconstruction, if needed."),
        ("Conclusion", 0.10, "Return to the opening question and distinguish evidence from inference."),
    ]
    lines = [
        f"# Episode blueprint: {topic}",
        f"- Period/location: {place}",
        f"- Target runtime: {target_minutes} minutes",
        f"- Audience: {_clean(audience, 300)}",
        f"- Narrative angle: {angle}",
        "",
        "## Editorial rules",
        "- Mark each substantive claim as documented, strongly inferred, debated, or unknown.",
        "- Attach a source note to factual claims; do not invent citations or quotations.",
        "- Label any composite person and reconstructed dialogue as fictionalized.",
        "- Do not present AI-generated scenes as archival footage.",
        "- Avoid implying that one person's experience represents an entire society.",
        "",
        "## Suggested structure",
    ]
    for name, fraction, note in sections:
        mins = target_minutes * fraction
        lines.append(f"- **{name}** (~{mins:.1f} min): {note}")
    lines += [
        "",
        "## Research checklist",
        "- Primary evidence: texts, inscriptions, objects, architecture, images or records.",
        "- Reputable modern scholarship and disagreements between scholars.",
        "- Evidence for ordinary people's lives, not only elites.",
        "- What remains uncertain and must not be dramatized as fact.",
        "",
        "## Production disclosure",
        "Use a clear disclosure that visuals may be AI-generated historical reconstructions "
        "and are not authentic archival footage.",
    ]
    return "\n".join(lines)


@mcp.tool()
def build_scene_prompt(
    scene_number: int,
    scene_purpose: str,
    period_location: str,
    visual_action: str,
    character_continuity: str = "",
    camera_and_lighting: str = "",
    style: str = "photorealistic, evidence-led historical reconstruction",
    clip_seconds: int = 8,
) -> str:
    """Build one copy-ready cinematic video scene prompt with continuity safeguards."""
    if scene_number < 1 or not 1 <= clip_seconds <= 30:
        return "scene_number must be positive and clip_seconds must be 1–30."
    fields = {
        "Scene purpose": scene_purpose,
        "Period/location": period_location,
        "Visual action": visual_action,
        "Character continuity": character_continuity or "Keep identities, age, face, clothing and props consistent with approved references.",
        "Camera and lighting": camera_and_lighting or "Use motivated camera movement, naturalistic light and clear spatial geography.",
        "Visual style": style,
    }
    for k, v in fields.items():
        fields[k] = _clean(v, 2500)
    if not fields["Visual action"] or not fields["Period/location"]:
        return "Provide visual_action and period_location."
    out = [
        f"SCENE {scene_number:03d} — {clip_seconds} seconds",
        f"Purpose: {fields['Scene purpose']}",
        f"Setting: {fields['Period/location']}",
        f"Action: {fields['Visual action']}",
        f"Continuity: {fields['Character continuity']}",
        f"Camera/light: {fields['Camera and lighting']}",
        f"Style: {fields['Visual style']}",
        "Historical guardrails: use only period-appropriate architecture, materials, garments and objects; "
        "avoid anachronisms. If a detail is uncertain, keep it visually restrained rather than inventing specificity.",
        "Audio: include location-appropriate ambience and restrained synchronized Foley; no modern sounds unless the scene requires them.",
        "Do not add on-screen text, subtitles, logos or watermarks unless explicitly requested.",
    ]
    return "\n".join(out)


@mcp.tool()
def classify_historical_claims(claims: str) -> str:
    """Organize supplied claims by evidence status; this tool does not fact-check them."""
    claims = _clean(claims)
    if not claims:
        return "Paste one claim per line."
    lines = [x.strip(" -\t") for x in claims.splitlines() if x.strip()]
    result = [
        "# Historical claim review worksheet",
        "",
        "This is an editorial triage, not independent verification. No claim is certified by this tool.",
        "",
    ]
    for i, claim in enumerate(lines, 1):
        result += [
            f"## Claim {i}: {claim}",
            "- Provisional status: **UNVERIFIED — source needed**",
            "- Evidence to seek: primary source / archaeological evidence / peer-reviewed scholarship.",
            "- Scope check: whose experience, where, when, and which social group?",
            "- Uncertainty or scholarly disagreement:",
            "- Safe narration wording until verified: “The available evidence suggests…”",
            "",
        ]
    return "\n".join(result)


@mcp.tool()
def create_audio_plan(
    scene_description: str,
    narration_text: str = "",
    ambience: str = "",
    foley_events: str = "",
    music_direction: str = "subtle, restrained documentary underscore; do not overpower narration",
) -> str:
    """Create a layered narration, ambience, Foley and music plan."""
    scene_description = _clean(scene_description, 3000)
    narration_text = _clean(narration_text, 4000)
    ambience = _clean(ambience, 1500)
    foley_events = _clean(foley_events, 1500)
    music_direction = _clean(music_direction, 1000)
    return "\n".join([
        "# Audio direction",
        f"Scene: {scene_description}",
        f"Narration: {narration_text or 'No spoken narration specified.'}",
        f"Ambience bed: {ambience or 'Use restrained, location-appropriate environmental ambience.'}",
        f"Synchronized Foley: {foley_events or 'Add only motivated, visible-action sounds.'}",
        f"Music: {music_direction}",
        "Mix: keep narration intelligible; duck music under speech; avoid exaggerated cinematic impacts; "
        "do not add sounds that imply actions not shown.",
    ])


@mcp.tool()
def check_visual_continuity(
    approved_reference: str,
    new_scene_description: str,
    fixed_details: str,
) -> str:
    """Compare a new scene description against user-supplied continuity rules."""
    ref = _clean(approved_reference, 4000)
    scene = _clean(new_scene_description, 4000)
    fixed = _clean(fixed_details, 3000)
    return "\n".join([
        "# Visual continuity checklist",
        "## Approved reference",
        ref,
        "## New scene",
        scene,
        "## Details that must remain fixed",
        fixed,
        "## Manual review required",
        "- Face, age, hairstyle and body proportions",
        "- Clothing, accessories and carried objects",
        "- Architecture, room layout, props and time-of-day continuity",
        "- Screen direction, eyelines and hand positions across adjacent shots",
        "- Any intentional change is motivated by the story",
        "",
        "This tool cannot inspect generated video frames; review the rendered result against the reference sheet.",
    ])


@mcp.tool()
def make_shot_list(scene_outline: str, clip_seconds: int = 8) -> str:
    """Turn a scene outline into a numbered shot-planning list."""
    outline = _clean(scene_outline, 10000)
    if not outline:
        return "Provide a scene outline, one beat per line."
    if not 1 <= clip_seconds <= 30:
        return "clip_seconds must be between 1 and 30."
    beats = [x.strip(" -\t") for x in outline.splitlines() if x.strip()]
    rows = [f"# Shot list ({clip_seconds}-second target clips)", ""]
    for i, beat in enumerate(beats, 1):
        rows += [
            f"## Clip {i:03d}",
            f"- Story beat: {beat}",
            "- Shot size: choose wide / medium / close-up according to story information.",
            "- Camera: one motivated movement at most.",
            "- Action: one clear primary action, readable within the clip duration.",
            "- Continuity: match previous and next clip's pose, props, screen direction and location.",
            "- Audio: specify dialogue, ambience and synchronized Foley separately.",
            "",
        ]
    rows.append(f"Estimated runtime: {len(beats) * clip_seconds / 60:.2f} minutes.")
    return "\n".join(rows)


@mcp.tool()
def export_production_pack(
    episode_title: str,
    research_notes: str,
    scene_plan: str,
    narration_and_audio: str = "",
) -> str:
    """Combine supplied production notes into a Markdown production-pack document."""
    title = _clean(episode_title, 500)
    research = _clean(research_notes, 10000)
    scenes = _clean(scene_plan, 16000)
    audio = _clean(narration_and_audio, 10000)
    return "\n".join([
        f"# Production pack: {title}",
        "",
        "## Research notes and evidence status",
        research or "Research notes not supplied.",
        "",
        "## Scene plan",
        scenes or "Scene plan not supplied.",
        "",
        "## Narration and audio",
        audio or "Audio plan not supplied.",
        "",
        "## Final quality-control gate",
        "- Verify sources and dates for every factual claim.",
        "- Label reconstructions and composite characters.",
        "- Check visual continuity and period accuracy.",
        "- Check narration timing against the actual edit.",
        "- Confirm music, image and footage usage rights.",
        "- Review the final export before publishing.",
    ])


def main() -> None:
    mcp.run(
    transport="streamable-http",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", "10000"))
    )

if __name__ == "__main__":
    main()
