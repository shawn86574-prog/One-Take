#!/usr/bin/env python3
"""Static validator for MiniMax H3 prompt structure. It does not predict render quality."""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path

BASE_FIELDS = ["integrated_multimodal_description", "overall_soundscape", "non_diegetic_music"]
REF_FIELDS = ["subject_definitions", "summary", "retention_analysis", "detailed_description", "overall_soundscape", "non_diegetic_music"]
VISUAL_RETENTION = {"fully_preserved", "partially_preserved", "attribute_transfer", "weak_reference"}
AUDIO_RETENTION = {"fully_copy", "partially_copy", "reference", "weak_reference"}


def strip_outer_fence(s: str) -> str:
    s = s.strip()
    m = re.fullmatch(r"```(?:text|txt|plaintext)?\s*\n(.*?)\n```", s, flags=re.S | re.I)
    return m.group(1).strip() if m else s


def fail(msg: str, errors: list[str]) -> None:
    errors.append(msg)


def parse_timestamp(value: str) -> float | None:
    m = re.fullmatch(r"(\d{2,}):(\d{2})\.(\d{3})", value)
    if not m:
        return None
    mm, ss, ms = int(m.group(1)), int(m.group(2)), int(m.group(3))
    if ss >= 60:
        return None
    return mm * 60 + ss + ms / 1000


def validate_base(text: str, mode: str, duration: float, errors: list[str]) -> None:
    lines = text.splitlines()
    field_lines = {}
    for field in BASE_FIELDS:
        hits = [i for i, line in enumerate(lines) if re.match(rf"^{re.escape(field)}\s*:", line)]
        if len(hits) != 1:
            fail(f"Base mode requires exactly one '{field}:' field; found {len(hits)}.", errors)
        else:
            field_lines[field] = hits[0]
    if len(field_lines) == 3:
        positions = [field_lines[x] for x in BASE_FIELDS]
        if positions != sorted(positions):
            fail("Base fields are not in required order: integrated_multimodal_description → overall_soundscape → non_diegetic_music.", errors)

    first = lines[0].strip() if lines else ""
    if mode == "i2va":
        expected = "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced."
        if first != expected:
            fail("I2VA first line does not match the required Picture 1 opening-frame alignment instruction.", errors)
    elif mode == "fl2va":
        pat = r"^How the reference pictures align with the target video — Picture 1 \(from Shot 1\) aligns with the 0\.00-second mark of the target video; Picture 2 \(from Shot (\d+)\) aligns with the ([0-9]+\.[0-9]{2})-second mark of the target video\.$"
        m = re.match(pat, first)
        if not m:
            fail("FL2VA first line does not match the required first/last-frame alignment format.", errors)
        elif abs(float(m.group(2)) - duration) > 0.011:
            fail(f"FL2VA final Picture 2 alignment ({m.group(2)}s) differs from supplied effective duration ({duration:.2f}s).", errors)
    elif mode == "l2va":
        pat = r"^How the reference pictures align with the target video — <Picture 1> \(from \[Shot (\d+)\]\) aligns with the ([0-9]+\.[0-9]{2})-second mark of the target video\.$"
        m = re.match(pat, first)
        if not m:
            fail("L2VA first line does not match the required last-frame alignment format.", errors)
        elif abs(float(m.group(2)) - duration) > 0.011:
            fail(f"L2VA Picture 1 alignment ({m.group(2)}s) differs from supplied effective duration ({duration:.2f}s).", errors)
    elif mode == "t2va" and first.startswith("For the target video,"):
        fail("T2VA must not include an image-alignment first line.", errors)

    # Shot labels are validated only inside integrated_multimodal_description;
    # mode-alignment headers may also mention [Shot 1]/[Shot N] and are not shot entries.
    shot_text = text
    if "integrated_multimodal_description" in field_lines and "overall_soundscape" in field_lines:
        shot_text = "\n".join(lines[field_lines["integrated_multimodal_description"]:field_lines["overall_soundscape"]])
    matches = list(re.finditer(r"\[Shot\s+(\d+)\](?:\s+At\s+(\d{2,}:\d{2}\.\d{3}),)?", shot_text))
    if not matches:
        fail("No [Shot N] marker found.", errors)
    else:
        seen_nums = []
        times = []
        for idx, m in enumerate(matches):
            n = int(m.group(1))
            stamp = m.group(2)
            seen_nums.append(n)
            if idx == 0 and n != 1:
                fail("The first shot marker must be [Shot 1].", errors)
            if idx == 0 and stamp:
                fail("[Shot 1] must not have a timestamp.", errors)
            if idx > 0:
                if n != seen_nums[-2] + 1:
                    fail(f"Shot numbering is not sequential at [Shot {n}].", errors)
                if not stamp:
                    fail(f"[Shot {n}] must have a timestamp in HH:MM.mmm format.", errors)
                else:
                    t = parse_timestamp(stamp)
                    if t is None:
                        fail(f"Invalid timestamp '{stamp}' on Shot {n}.", errors)
                    else:
                        if times and t <= times[-1]:
                            fail("Shot timestamps must be strictly increasing.", errors)
                        if t >= duration:
                            fail(f"Shot {n} cut timestamp {stamp} is not inside the {duration:.3f}s clip.", errors)
                        times.append(t)
        # Consecutive repeat of same shot label is discouraged in final H3 prompt.
        if len(matches) != len(set((m.group(1), m.start()) for m in matches)):
            pass

    if mode == "i2va" and "<Picture 1>" not in text:
        fail("I2VA requires <Picture 1> in the prompt body.", errors)


def validate_ref2va(text: str, duration: float, errors: list[str]) -> None:
    lines = text.splitlines()
    found = []
    for field in REF_FIELDS:
        hits = [i for i, line in enumerate(lines) if line.strip() == field]
        if len(hits) != 1:
            fail(f"Ref2VA requires exactly one '{field}' heading on its own line; found {len(hits)}.", errors)
        else:
            found.append((field, hits[0]))
    if len(found) == len(REF_FIELDS):
        pos = [i for _, i in found]
        if pos != sorted(pos):
            fail("Ref2VA section headings are not in the required six-section order.", errors)

    sections = {}
    if len(found) == len(REF_FIELDS):
        for i, (name, start) in enumerate(found):
            end = found[i+1][1] if i + 1 < len(found) else len(lines)
            sections[name] = "\n".join(lines[start+1:end]).strip()

    # Extract independently tracked definitions. A Picture/Video cited only as provenance
    # inside another Subject definition need not get its own retention row.
    definitions_text = sections.get("subject_definitions", "")
    defined_pairs = re.findall(r"^\s*<(Subject|Picture|Video|Audio)\s+(\d+)>\s*:", definitions_text, flags=re.M)
    defined = set(defined_pairs)
    defined_labels = {f"<{kind} {num}>" for kind, num in defined}

    # References outside subject_definitions must resolve to a separately defined label.
    non_definition_text = "\n".join(v for k, v in sections.items() if k != "subject_definitions")
    used_labels = set(re.findall(r"<(?:Subject|Picture|Video|Audio)\s+\d+>", non_definition_text))
    for label in sorted(used_labels):
        if label not in defined_labels:
            fail(f"Reference label {label} is used outside subject_definitions but is not defined.", errors)

    # Retention rows: one line per independently tracked label, with role-specific marker.
    ret = sections.get("retention_analysis", "")
    retention_rows = {}
    for row in ret.splitlines():
        m = re.match(r"^\s*<(Subject|Picture|Video|Audio)\s+(\d+)>.*", row)
        if m:
            retention_rows[(m.group(1), m.group(2))] = row
    for kind, num in defined:
        if (kind, num) not in retention_rows:
            fail(f"Defined source label <{kind} {num}> has no retention_analysis row.", errors)
    for (kind, num), row in retention_rows.items():
        allowed = AUDIO_RETENTION if kind == "Audio" else VISUAL_RETENTION
        marker = re.search(r"\b([a-z_]+)\s*-", row)
        if marker is None or marker.group(1) not in allowed:
            fail(f"Retention row for <{kind} {num}> is missing a valid role-specific retention status.", errors)

    # summary must identify the operation type in a bracketed prefix.
    summary = sections.get("summary", "").strip()
    task_prefix = re.match(r"^\[([^]]+)\]", summary)
    allowed_tasks = {"keyframe completion", "reference generation", "video editing", "video continuation", "audio reuse", "audio reference"}
    if not task_prefix:
        fail("Ref2VA summary must begin with a bracketed task-type prefix, e.g. [reference generation].", errors)
    else:
        task_types = [x.strip() for x in task_prefix.group(1).split("+")]
        invalid = [x for x in task_types if x not in allowed_tasks]
        if invalid:
            fail("Ref2VA summary contains unsupported task type(s): " + ", ".join(invalid), errors)

    # Shot markers and timeline
    shot_matches = list(re.finditer(r"\[Shot\s+(\d+)\](?:\s+At\s+(\d{2,}:\d{2}\.\d{3}),)?", sections.get("detailed_description", "")))
    if not shot_matches:
        fail("Ref2VA detailed_description has no [Shot N] marker.", errors)
    else:
        if int(shot_matches[0].group(1)) != 1 or shot_matches[0].group(2):
            fail("Ref2VA first shot must be [Shot 1] without a timestamp.", errors)
        previous_num, previous_time = 1, 0.0
        for m in shot_matches[1:]:
            n, stamp = int(m.group(1)), m.group(2)
            if n != previous_num + 1:
                fail("Ref2VA shot numbers must increase sequentially.", errors)
            if not stamp:
                fail(f"Ref2VA [Shot {n}] requires a cut timestamp.", errors)
            else:
                t = parse_timestamp(stamp)
                if t is None or t <= previous_time or t >= duration:
                    fail(f"Ref2VA Shot {n} has invalid or out-of-range timestamp '{stamp}'.", errors)
                else:
                    previous_time = t
            previous_num = n

    for name in ["overall_soundscape", "non_diegetic_music"]:
        if not sections.get(name, "").strip():
            fail(f"Ref2VA section '{name}' is empty; use content or N/A.", errors)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("prompt", type=Path, help="Text file containing the final H3 prompt")
    ap.add_argument("--mode", required=True, choices=["t2va", "i2va", "fl2va", "l2va", "ref2va"])
    ap.add_argument("--duration", required=True, type=float, help="Effective output duration in seconds")
    args = ap.parse_args()
    if args.duration <= 0:
        print("ERROR: duration must be greater than zero", file=sys.stderr)
        return 2
    text = strip_outer_fence(args.prompt.read_text(encoding="utf-8"))
    errors: list[str] = []
    if "```" in text:
        fail("Do not include Markdown code fences inside the model-facing prompt file.", errors)
    if args.mode == "ref2va":
        validate_ref2va(text, args.duration, errors)
    else:
        validate_base(text, args.mode, args.duration, errors)
    if errors:
        print(f"FAIL — {len(errors)} issue(s):")
        for e in errors:
            print(f"- {e}")
        print("\nStatic validation only. Fix syntax/structure before judging render quality.")
        return 1
    print(f"PASS — {args.mode.upper()} prompt structure looks consistent for {args.duration:.2f}s.")
    print("This does not validate semantic correctness, model support, audio quality, reference-port mapping, or rendered video quality.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
