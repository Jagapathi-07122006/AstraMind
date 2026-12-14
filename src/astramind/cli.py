import argparse, json
from pathlib import Path
from .core import create_study_plan, generate_revision_cards

def main():
    parser = argparse.ArgumentParser(description="Create a study plan and optional revision cards.")
    parser.add_argument("--topics", required=True, help="Comma-separated topic names")
    parser.add_argument("--minutes", required=True, type=int)
    parser.add_argument("--notes")
    parser.add_argument("--cards", action="store_true")
    parser.add_argument("--format", choices=["json", "markdown"], default="json")
    parser.add_argument("--output")
    args = parser.parse_args()
    topics = [x.strip() for x in args.topics.split(",") if x.strip()]
    plan = create_study_plan(topics, args.minutes)
    result = {"study_plan": plan}
    if args.cards:
        if not args.notes:
            parser.error("--cards requires --notes")
        result["revision_cards"] = generate_revision_cards(Path(args.notes).read_text(encoding="utf-8"))
    if args.format == "json":
        output = json.dumps(result, indent=2)
    else:
        lines = ["# AstraMind Study Plan", "", f"**Available time:** {plan['available_minutes']} minutes", "", "## Study blocks"]
        for block in plan["blocks"]:
            lines.append(f"- **{block['topic']}** — {block['duration_minutes']} minutes. {block['review_action']}")
        if "revision_cards" in result:
            lines += ["", "## Revision cards"]
            for card in result["revision_cards"]:
                lines += [f"### {card['prompt']}", card["answer"], ""]
        output = "\n".join(lines) + "\n"
    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
        print(f"Study material written to {args.output}")
    else:
        print(output)

if __name__ == "__main__":
    main()
