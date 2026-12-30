"""Parse ME2009 Markdown study files into data.json for the GitHub Pages web app."""

import json
import os
import re
from pathlib import Path
from typing import TypedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMAGE = re.compile(r"!\[([^\]\n]+)\]\(([^)\n]+)\)")
INDENTED_IMAGE = re.compile(r"\s+" + IMAGE.pattern)


class Answer(TypedDict):
    answer: str
    difficulty: str
    source: str


class Question(Answer):
    question: str
    options: dict[str, str]


class TheoryQuestion(Question):
    id: int
    part: int
    explanation: str


class Sample(Question):
    id: str
    solution: str


class PracticeAnswer(Answer):
    topicId: int
    explanation: str


class PracticeQuestion(PracticeAnswer):
    id: int
    question: str
    options: dict[str, str]


class Topic(TypedDict):
    id: int
    title: str
    method: list[str]
    samples: list[Sample]
    questions: list[PracticeQuestion]


class FormulaBlock(TypedDict):
    subtitle: str | None
    notes: list[str]
    headers: list[str]
    rows: list[list[str]]


def read_md(filename: str) -> str:
    with open(os.path.join(ROOT, filename), encoding="utf-8") as f:
        return f.read()


def parse_options_and_stem(block: str) -> tuple[str, dict[str, str], str]:
    """Split a question/sample block into (stem, options_dict, remainder_after_D)."""
    m_a = re.search(r"(?m)^A\.\s+", block)
    if not m_a:
        raise ValueError(f"Missing option A in block: {block[:120]}")
    stem = block[: m_a.start()].strip()
    rest = block[m_a.start() :]
    lines = rest.splitlines()
    opts = {}
    idx = 0
    for letter in ("A", "B", "C", "D"):
        if idx >= len(lines) or not lines[idx].startswith(f"{letter}. "):
            raise ValueError(f"Expected option {letter} in: {rest[:200]}")
        opts[letter] = lines[idx][3:].strip()
        idx += 1
    remainder = "\n".join(lines[idx:]).strip()
    return stem, opts, remainder


def parse_theory(md: str) -> list[TheoryQuestion]:
    split_idx = md.find("# PHẦN ĐÁP ÁN")
    assert split_idx != -1, "Missing '# PHẦN ĐÁP ÁN' in 01_Ly_Thuyet_MCQ.md"
    body = md[:split_idx]
    ans_section = md[split_idx:]

    # Quick answer table cross-check
    tbl = {}
    for row in re.finditer(r"(?m)^\|\s*\*\*(\d+)–(\d+)\*\*\s*\|(.+)\|$", ans_section):
        start = int(row.group(1))
        for i, cell in enumerate(row.group(3).split("|")):
            tbl[start + i] = cell.strip()

    # Detailed explanations
    exp_part = ans_section[ans_section.find("## Giải Thích Chi Tiết") :]
    pat_exp = re.compile(
        r"^- \*\*Câu (\d+) — Đáp án: ([ABCD])\*\* \*\(Độ khó: ([^)]+)\)\* — (.+?) — \*\*\[Nguồn: ([^\]]+)\]\*\*$"
    )
    meta = {}
    for line in exp_part.splitlines():
        if line.startswith("- **Câu "):
            m = pat_exp.match(line.strip())
            if not m:
                raise ValueError(f"Cannot parse theory explanation: {line[:150]}")
            qid = int(m.group(1))
            meta[qid] = {
                "answer": m.group(2),
                "difficulty": m.group(3).strip(),
                "explanation": m.group(4).strip(),
                "source": m.group(5).strip(),
            }

    # Questions
    items: list[TheoryQuestion] = []
    q_blocks = re.split(r"(?m)(?=^\*\*Câu \d+\.\*\*)", body)
    for b in q_blocks:
        mh = re.match(r"^\*\*Câu (\d+)\.\*\*\s*", b)
        if not mh:
            continue
        qid = int(mh.group(1))
        content = b[mh.end() :]
        # Strip trailing section heading or ---
        content = re.split(r"(?m)^(?:## |---)", content, maxsplit=1)[0].strip()
        stem, opts, _ = parse_options_and_stem(content)
        assert qid in meta, f"Missing explanation for theory Q{qid}"
        assert tbl.get(qid) == meta[qid]["answer"], f"Table mismatch on theory Q{qid}"
        part = (qid - 1) // 50 + 1
        items.append(
            {
                "id": qid,
                "part": part,
                "question": stem,
                "options": opts,
                "answer": meta[qid]["answer"],
                "difficulty": meta[qid]["difficulty"],
                "explanation": meta[qid]["explanation"],
                "source": meta[qid]["source"],
            }
        )

    assert len(items) == 200, f"Expected 200 theory items, got {len(items)}"
    assert [x["id"] for x in items] == list(range(1, 201)), "Theory IDs not 1..200"
    for x in items:
        assert all(x["options"][k] for k in ("A", "B", "C", "D"))
        assert x["answer"] in ("A", "B", "C", "D")
        assert x["explanation"] and x["source"]
    return items


def parse_practice(md: str) -> list[Topic]:
    split_idx = md.find("# PHẦN ĐÁP ÁN")
    assert split_idx != -1, "Missing '# PHẦN ĐÁP ÁN' in 02_Bai_Tap_MCQ.md"
    body = md[:split_idx]
    ans_section = md[split_idx:]

    # Quick answer table
    tbl_section = ans_section[: ans_section.find("## Nguồn đối chiếu")]
    tbl = {int(n): a for n, a in re.findall(r"\*\*(\d+):\*\*\s*([ABCD])", tbl_section)}

    # Sample references
    ref_section = ans_section[
        ans_section.find("## Nguồn đối chiếu") : ans_section.find("## Lời giải chi tiết")
    ]
    pat_ref = re.compile(
        r"^- \*\*Mẫu (\d+\.\d+) — Đáp án: ([ABCD])\*\* \*\(Độ khó: ([^)]+)\)\* — \*\*\[Nguồn: ([^\]]+)\]\*\*$"
    )
    sample_refs = {}
    for line in ref_section.splitlines():
        if line.startswith("- **Mẫu "):
            m = pat_ref.match(line.strip())
            if not m:
                raise ValueError(f"Cannot parse sample ref: {line[:150]}")
            sample_refs[m.group(1)] = {
                "answer": m.group(2),
                "difficulty": m.group(3).strip(),
                "source": m.group(4).strip(),
            }

    # Practice detailed explanations
    exp_section = ans_section[ans_section.find("## Lời giải chi tiết") :]
    pat_exp = re.compile(
        r"^- \*\*Câu (\d+) \(Dạng (\d+)\) — Đáp án: ([ABCD])\*\* \*\(Độ khó: ([^)]+)\)\* — (.+?) — \*\*\[Nguồn: ([^\]]+)\]\*\*$"
    )
    q_meta: dict[int, PracticeAnswer] = {}
    exp_lines = exp_section.splitlines()
    for idx, line in enumerate(exp_lines):
        if line.startswith("- **Câu "):
            m = pat_exp.match(line.strip())
            if not m:
                raise ValueError(f"Cannot parse practice explanation: {line[:150]}")
            qid = int(m.group(1))
            q_meta[qid] = {
                "topicId": int(m.group(2)),
                "answer": m.group(3),
                "difficulty": m.group(4).strip(),
                "explanation": m.group(5).strip(),
                "source": m.group(6).strip(),
            }
            if idx + 1 < len(exp_lines) and INDENTED_IMAGE.fullmatch(exp_lines[idx + 1]):
                q_meta[qid]["explanation"] += "\n\n" + exp_lines[idx + 1].strip()

    topics: list[Topic] = []
    sections = re.split(r"(?m)(?=^## Dạng \d+:)", body)
    total_samples = 0
    total_questions = 0

    for sec in sections:
        mh = re.match(r"^## Dạng (\d+):\s*(.+)$", sec, re.M)
        if not mh:
            continue
        tid = int(mh.group(1))
        title = mh.group(2).strip()

        # Method bullets
        m_meth = re.search(
            r"### Phương pháp giải nhanh\s+(.*?)\s+### Bài giải mẫu", sec, re.S
        )
        assert m_meth, f"Missing method section in Dạng {tid}"
        method_bullets = [
            re.sub(r"^-\s+", "", ln.strip())
            for ln in m_meth.group(1).splitlines()
            if ln.strip().startswith("- ")
        ]

        # Worked samples
        m_samp = re.search(
            r"### Bài giải mẫu\s+(.*?)\s+### Bài tập tự luyện", sec, re.S
        )
        assert m_samp, f"Missing samples section in Dạng {tid}"
        samples: list[Sample] = []
        for sb in re.split(r"(?m)(?=^\*\*Mẫu \d+\.\d+\.\*\*)", m_samp.group(1)):
            ms = re.match(r"^\*\*Mẫu (\d+\.\d+)\.\*\*\s*(?:\*\(([^)]+)\)\*\s*)?", sb)
            if not ms:
                continue
            sid = ms.group(1)
            content = sb[ms.end() :].strip()
            stem, opts, rem = parse_options_and_stem(content)
            # Extract blockquote solution (strip leading '> ')
            sol_lines = [
                re.sub(r"^\s*>\s?", "", ln)
                for ln in rem.splitlines()
                if ln.strip().startswith(">")
            ]
            sol_text = "\n".join(sol_lines)
            m_ans = re.search(r"\*\*Đáp án:\s*([ABCD])\*\*", sol_text)
            assert m_ans, f"Missing answer inside Mẫu {sid}"
            ans = m_ans.group(1)
            sol_clean = re.sub(r"\*\*Đáp án:\s*[ABCD]\*\*", "", sol_text)
            sol_clean = re.sub(r"^\s*\*\*Lời giải mẫu:\*\*\s*", "", sol_clean.strip())
            sol_clean = sol_clean.strip()
            ref = sample_refs[sid]
            assert ref["answer"] == ans, f"Sample {sid} answer mismatch"
            samples.append(
                {
                    "id": sid,
                    "difficulty": ref["difficulty"],
                    "question": stem,
                    "options": opts,
                    "solution": sol_clean,
                    "answer": ans,
                    "source": ref["source"],
                }
            )
            total_samples += 1

        # Practice questions
        prac_part = sec[sec.find("### Bài tập tự luyện") :]
        questions: list[PracticeQuestion] = []
        for qb in re.split(r"(?m)(?=^\*\*Câu \d+\.\*\*)", prac_part):
            mq = re.match(r"^\*\*Câu (\d+)\.\*\*\s*", qb)
            if not mq:
                continue
            qid = int(mq.group(1))
            content = re.split(r"(?m)^---", qb[mq.end() :], maxsplit=1)[0].strip()
            stem, opts, _ = parse_options_and_stem(content)
            meta = q_meta[qid]
            assert meta["topicId"] == tid, f"Topic mismatch for Q{qid}"
            assert tbl.get(qid) == meta["answer"], f"Table mismatch for practice Q{qid}"
            questions.append(
                {
                    "id": qid,
                    "topicId": tid,
                    "question": stem,
                    "options": opts,
                    "answer": meta["answer"],
                    "difficulty": meta["difficulty"],
                    "explanation": meta["explanation"],
                    "source": meta["source"],
                }
            )
            total_questions += 1

        assert len(samples) == 2, f"Expected 2 samples in Dạng {tid}, got {len(samples)}"
        assert len(questions) == 10, f"Expected 10 questions in Dạng {tid}, got {len(questions)}"
        topics.append(
            {
                "id": tid,
                "title": title,
                "method": method_bullets,
                "samples": samples,
                "questions": questions,
            }
        )

    assert len(topics) == 12, f"Expected 12 topics, got {len(topics)}"
    assert total_samples == 24
    assert total_questions == 120
    return topics


def validate_figures(topics: list[Topic]) -> None:
    """Check image ownership and keep solution figures out of question stems."""
    referenced: set[str] = set()

    def register(text: str, expected: str) -> None:
        for alt, src in IMAGE.findall(text):
            if not alt.strip() or src != f"figures/{expected}.svg":
                raise ValueError(f"Unexpected image for {expected}: {src!r} ({alt!r})")
            if src in referenced:
                raise ValueError(f"Duplicate image: {src}")
            referenced.add(src)

    for topic in topics:
        prefix = f"d{topic['id']:02d}_"
        for sample in topic["samples"]:
            name = prefix + "m" + sample["id"].replace(".", "_")
            register(sample["question"], name)
            register(sample["solution"], name + "_sol")
        for question in topic["questions"]:
            name = f"{prefix}c{question['id']:03d}"
            register(question["question"], name)
            register(question["explanation"], name + "_sol")

    available = {
        path.relative_to(ROOT).as_posix()
        for path in Path(ROOT, "figures").rglob("*.svg")
        if path.is_file()
    }
    missing, orphans = referenced - available, available - referenced
    if missing or orphans:
        raise ValueError(f"Missing SVGs: {sorted(missing)}. Orphan SVGs: {sorted(orphans)}")
    solutions = sum(src.endswith("_sol.svg") for src in referenced)
    if len(referenced) != 62 or solutions != 12:
        raise ValueError(
            f"Expected 62 SVGs including 12 solutions, got {len(referenced)} and {solutions}"
        )
    print(f"Validated {len(referenced)} SVGs (50 questions, {solutions} solutions)")


def split_table_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", s)]


def parse_formulas_and_flashcards(
    md: str,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    # Remove top-level H1 & header quote
    h2_parts = re.split(r"(?m)(?=^## )", md)
    sections: list[dict[str, object]] = []
    flashcards: list[dict[str, object]] = []
    fc_id = 1

    for part in h2_parts:
        if not part.startswith("## "):
            continue
        lines = part.splitlines()
        title = lines[0][3:].strip()
        sec_idx = len(sections) + 1
        # Short label for filter chips
        m_num = re.match(r"^(\d+)\.\s*(.+)$", title)
        if m_num:
            num = int(m_num.group(1))
            short_map = {
                1: "1. Sơ đồ khối",
                2: "2. Laplace & TF",
                3: "3. Đáp ứng thời gian",
                4: "4. Điều khiển PID",
                5: "5. Routh–Hurwitz",
                6: "6. Gán cực",
                7: "7. Bode & PM/GM",
                8: "8. Cảm biến & ADC",
                9: "9. Động cơ & PWM",
                10: "10. Hysteresis & SFC",
            }
            short = short_map.get(num, f"Mục {num}")
        else:
            short = "MATLAB"

        blocks = []
        current: FormulaBlock = {"subtitle": None, "notes": [], "headers": [], "rows": []}
        i = 1
        while i < len(lines):
            ln = lines[i]
            s = ln.strip()
            if not s or re.match(r"^-{3,}$", s):
                i += 1
                continue
            if s.startswith("### "):
                if current["headers"] or current["notes"]:
                    blocks.append(current)
                current = {
                    "subtitle": s[4:].strip(),
                    "notes": [],
                    "headers": [],
                    "rows": [],
                }
                i += 1
                continue
            if s.startswith(">"):
                qtext = re.sub(r"^\s*>\s?", "", s)
                current["notes"].append(qtext)
                i += 1
                continue
            if (
                s.startswith("|")
                and s.endswith("|")
                and i + 1 < len(lines)
                and re.match(r"^\|[\s:\-|]+\|$", lines[i + 1].strip())
            ):
                if current["headers"]:
                    blocks.append(current)
                    current = {
                        "subtitle": current["subtitle"],
                        "notes": [],
                        "headers": [],
                        "rows": [],
                    }
                headers = split_table_row(s)
                i += 2
                rows = []
                while (
                    i < len(lines)
                    and lines[i].strip().startswith("|")
                    and lines[i].strip().endswith("|")
                ):
                    rows.append(split_table_row(lines[i]))
                    i += 1
                current["headers"] = headers
                current["rows"] = rows

                # Auto-extract flashcards from 4-col formula tables & 3-col MATLAB table
                is_formula_tbl = (
                    len(headers) == 4 and "Công thức" in headers[1]
                )
                is_matlab_tbl = (
                    len(headers) == 3 and "Lệnh" in headers[1]
                )
                if is_formula_tbl:
                    for r in rows:
                        if len(r) < 4:
                            continue
                        notes_col = r[3]
                        has_errata = bool(
                            re.search(r"Lỗi slide|Cảnh báo lỗi slide", notes_col, re.I)
                        )
                        flashcards.append(
                            {
                                "id": fc_id,
                                "sectionId": sec_idx,
                                "sectionTitle": short,
                                "front": r[0],
                                "formula": r[1],
                                "symbols": r[2],
                                "notes": notes_col,
                                "hasErrata": has_errata,
                            }
                        )
                        fc_id += 1
                elif is_matlab_tbl:
                    for r in rows:
                        if len(r) < 3:
                            continue
                        flashcards.append(
                            {
                                "id": fc_id,
                                "sectionId": sec_idx,
                                "sectionTitle": short,
                                "front": f"Lệnh MATLAB: {r[0]}",
                                "formula": r[1],
                                "symbols": "",
                                "notes": r[2],
                                "hasErrata": False,
                            }
                        )
                        fc_id += 1
                continue
            i += 1

        if current["headers"] or current["notes"]:
            blocks.append(current)

        sections.append(
            {
                "id": sec_idx,
                "shortTitle": short,
                "title": title,
                "blocks": blocks,
            }
        )

    assert len(sections) == 11, f"Expected 11 formula sections, got {len(sections)}"
    assert len(flashcards) >= 90, f"Expected >= 90 flashcards, got {len(flashcards)}"
    return sections, flashcards


def main() -> None:
    theory = parse_theory(read_md("01_Ly_Thuyet_MCQ.md"))
    topics = parse_practice(read_md("02_Bai_Tap_MCQ.md"))
    validate_figures(topics)
    formulas, flashcards = parse_formulas_and_flashcards(
        read_md("03_Tong_Hop_Cong_Thuc.md")
    )

    errata_count = sum(1 for fc in flashcards if fc["hasErrata"])
    sample_count = sum(len(t["samples"]) for t in topics)
    practice_count = sum(len(t["questions"]) for t in topics)
    data = {
        "meta": {
            "course": "ME2009",
            "title": "Kỹ Thuật Điều Khiển Tự Động — Ôn Thi Cuối Kỳ",
            "subtitle": "Tổng hợp tài liệu L1–L14 • ĐHBK TP.HCM (HCMUT)",
            "pdfs": [
                {
                    "label": "Lý thuyết MCQ (200 câu)",
                    "file": "./01_Ly_Thuyet_MCQ.pdf",
                    "pages": 46,
                },
                {
                    "label": "Bài tập MCQ (24 mẫu + 120 câu)",
                    "file": "./02_Bai_Tap_MCQ.pdf",
                    "pages": 77,
                },
                {
                    "label": "Tổng hợp Công thức (L1–L14)",
                    "file": "./03_Tong_Hop_Cong_Thuc.pdf",
                    "pages": 11,
                },
            ],
            "counts": {
                "theory": len(theory),
                "topics": len(topics),
                "samples": sample_count,
                "practice": practice_count,
                "formulas": len(formulas),
                "flashcards": len(flashcards),
                "errata": errata_count,
            },
        },
        "theory": theory,
        "topics": topics,
        "formulas": formulas,
        "flashcards": flashcards,
    }

    out_path = os.path.join(ROOT, "data.json")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))

    size_kb = os.path.getsize(out_path) / 1024
    print(
        f"Generated {out_path} ({size_kb:.1f} KB): "
        f"theory={len(theory)}, topics={len(topics)}, "
        f"samples={sample_count}, practice={practice_count}, "
        f"formulas={len(formulas)}, flashcards={len(flashcards)} (errata={errata_count})"
    )


if __name__ == "__main__":
    main()
