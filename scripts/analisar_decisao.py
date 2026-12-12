#!/usr/bin/env python3
"""Monta um briefing de decisão usando apenas uma fixture local declarada."""
from __future__ import annotations

import argparse
import html
import json
from pathlib import Path
import re
import sys
import unicodedata
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_FIXTURE = ROOT / "dados" / "caso_horario.json"


def load_fixture(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("fixture deve ser um objeto JSON")
    required = {"fixture_id", "evidence_class", "title", "alternatives", "metric", "evidence", "decision_boundary"}
    missing = sorted(required - data.keys())
    if missing:
        raise ValueError("fixture sem campos obrigatórios: " + ", ".join(missing))
    def require_strings(obj: Any, fields: tuple[str, ...]) -> None:
        if not isinstance(obj, dict) or any(not isinstance(obj.get(key), str) for key in fields):
            raise ValueError("fixture contém campos ausentes ou com tipo inválido")

    require_strings(data, ("fixture_id", "evidence_class", "title", "decision_boundary"))
    for optional in ("decision_owner", "as_of", "context", "review_trigger"):
        if optional in data and not isinstance(data[optional], str):
            raise ValueError("fixture contém campos ausentes ou com tipo inválido")
    if not isinstance(data["alternatives"], list) or not isinstance(data["evidence"], list):
        raise ValueError("alternativas e evidências devem ser listas")
    if not isinstance(data.get("hypotheses", []), list) or any(not isinstance(x, str) for x in data.get("hypotheses", [])):
        raise ValueError("hipóteses devem ser textos")
    for item in data["alternatives"]:
        require_strings(item, ("id", "name", "tradeoff"))
    for item in data["evidence"]:
        require_strings(item, ("claim", "source", "source_type", "observed_at", "limitation"))
    require_strings(data["metric"], ("name", "unit", "comparison", "success_threshold"))
    if data["evidence_class"] != "synthetic_fixture":
        raise ValueError("este protótipo aceita somente evidence_class=synthetic_fixture")
    if not data["alternatives"] or not data["evidence"]:
        raise ValueError("fixture precisa ter alternativas e evidências explícitas")
    for item in data["evidence"]:
        if item.get("source_type") != "synthetic_fixture":
            raise ValueError("fonte externa não suportada; mantenha fixture sintética explicitamente marcada")
    return data


def build_report(question: str, data: dict[str, Any]) -> dict[str, Any]:
    if not question.strip():
        raise ValueError("informe uma pergunta de decisão")
    return {
        "question": question.strip(),
        "decision": data["title"],
        "decision_owner": data.get("decision_owner", "pessoa responsável"),
        "evidence_class": data["evidence_class"],
        "fixture_id": data["fixture_id"],
        "as_of": data.get("as_of", "não informado"),
        "context": data.get("context", "não informado"),
        "observations": data["evidence"],
        "hypotheses": data.get("hypotheses", []),
        "alternatives": data["alternatives"],
        "metric": data["metric"],
        "decision_status": "em aberto",
        "review_trigger": data.get("review_trigger", "a definir pela pessoa responsável"),
        "limits": [
            "Todos os dados deste exemplo são sintéticos e não descrevem negócio real.",
            "Nenhuma pesquisa externa, fonte ao vivo ou dado real foi consultado.",
            "Não há base para estimar demanda, retorno, causalidade ou confiança estatística.",
            "A resposta estrutura alternativas; a decisão permanece com a pessoa responsável."
        ],
        "decision_boundary": data["decision_boundary"]
    }


def question_matches_fixture(question: str, data: dict[str, Any]) -> bool:
    """Recognize only explicit mentions of the one synthetic fixture topic."""
    text = unicodedata.normalize("NFKD", question.casefold())
    text = "".join(char for char in text if not unicodedata.combining(char))
    words = set(re.findall(r"[a-z0-9]+", text))
    return bool(words & {"atendimento", "horario"})


def asks_for_decision(question: str) -> bool:
    text = unicodedata.normalize("NFKD", question.casefold())
    text = "".join(char for char in text if not unicodedata.combining(char))
    words = set(re.findall(r"[a-z0-9]+", text))
    return bool(words & {"devo", "devemos", "decidir", "decisao", "vale", "ampliar", "ampliacao", "abrir", "estender", "teste"})


def process_turns(turns: list[str], data: dict[str, Any]) -> list[dict[str, Any]]:
    """Process a short deterministic conversation while retaining topic context."""
    transcript: list[dict[str, Any]] = []
    pending_fixture = False
    for turn in turns:
        normalized = turn.strip()
        if not normalized:
            continue
        in_scope = question_matches_fixture(normalized, data)
        resume = pending_fixture and any(word in normalized.casefold() for word in ("voltando", "retomando", "sobre isso"))
        alternative_match = None
        if pending_fixture:
            alternative_match = re.search(r"\balternativa\s+([abc])\b", normalized.casefold())
            if alternative_match is None:
                alternative_match = re.fullmatch(r"\s*([abc])\s*\??\s*", normalized.casefold())
        if alternative_match:
            option_id = alternative_match.group(1).upper()
            option = next((item for item in data["alternatives"] if item["id"] == option_id), None)
            if option:
                transcript.append({
                    "user": normalized,
                    "assistant": f"No contexto da fixture sintética, a alternativa {option_id} é “{option['name']}”. Tradeoff registrado: {option['tradeoff']} Isso apenas recupera o dado da fixture; não é uma recomendação.",
                    "topic": data["fixture_id"],
                    "evidence_class": "synthetic_fixture",
                    "report": None,
                })
                continue
        if in_scope and not asks_for_decision(normalized):
            pending_fixture = True
            transcript.append({
                "user": normalized,
                "assistant": "A fixture diz apenas que a loja é fictícia e não há dados reais de demanda. Ela lista hipóteses e métricas possíveis, mas não sustenta fatos sobre clientes. Qual aspecto você quer explorar? Nenhuma recomendação é necessária para esta curiosidade.",
                "topic": data["fixture_id"],
                "evidence_class": "synthetic_fixture",
                "report": None,
            })
        elif in_scope or resume:
            was_pending = pending_fixture
            pending_fixture = True
            transcript.append({
                "user": normalized,
                "assistant": ("Retomando o tema da fixture sintética de horário." if was_pending else "Sobre a pergunta de horário de atendimento: a fixture é sintética e não contém dados reais de demanda.") + " Há alternativas descritas, mas nenhum dado real de demanda; a decisão permanece em aberto. Você pode comparar opções ou definir que evidência coletar.",
                "topic": data["fixture_id"],
                "evidence_class": "synthetic_fixture",
                "report": build_report(normalized if in_scope else "Retomada do tema de horário de atendimento", data),
            })
        elif pending_fixture:
            transcript.append({
                "user": normalized,
                "assistant": "Esse assunto muda o tema. Esta demonstração não tem evidência sobre ele, então não vou inferir fatos. Posso registrar como hipótese ou você pode fornecer uma fonte autorizada. O contexto anterior sobre horário fica preservado para retomada.",
                "topic": "fora_da_fixture",
                "evidence_class": "none",
                "report": None,
            })
        else:
            transcript.append({
                "user": normalized,
                "assistant": "Posso conversar sobre a pergunta, mas esta demonstração só tem uma fixture sintética sobre horário de atendimento. Ainda não há base para uma recomendação. Qual tema ou evidência autorizada você gostaria de explorar?",
                "topic": "aberto",
                "evidence_class": "none",
                "report": None,
            })
    return transcript


def markdown_text(value: str) -> str:
    """Renderiza dados como texto, não como HTML ou sintaxe Markdown."""
    text = html.escape(value, quote=True).replace("\r", " ").replace("\n", " ")
    return re.sub(r"([\\`*_{}\[\]()#+.!|>~-])", r"\\\1", text)


def safe_values(value: Any) -> Any:
    if isinstance(value, str):
        return markdown_text(value)
    if isinstance(value, list):
        return [safe_values(item) for item in value]
    if isinstance(value, dict):
        return {key: safe_values(item) for key, item in value.items()}
    return value


def render_markdown(report: dict[str, Any]) -> str:
    report = safe_values(report)
    lines = [
        "# Briefing de decisão (fixture sintética)",
        "",
        f"**Pergunta:** {report['question']}",
        f"**Tema:** {report['decision']}",
        f"**Responsável pela decisão:** {report['decision_owner']}",
        f"**Corte da fixture:** {report['as_of']} · `{report['fixture_id']}`",
        "",
        "## Contexto e evidência",
        "",
        report["context"],
        "",
    ]
    for item in report["observations"]:
        lines.extend([f"- **Observação marcada como sintética:** {item['claim']}", f"  Fonte: {item['source']} ({item['source_type']}; {item['observed_at']}). Limite: {item['limitation']}"])
    lines.extend(["", "## Hipóteses", ""])
    lines.extend(f"- {item}" for item in report["hypotheses"])
    lines.extend(["", "## Alternativas e tradeoffs", ""])
    lines.extend(f"- **{item['id']}. {item['name']}:** {item['tradeoff']}" for item in report["alternatives"])
    metric = report["metric"]
    lines.extend(["", "## Métrica proposta", "", f"{metric['name']} ({metric['unit']}). {metric['comparison']}", f"Limiar: {metric['success_threshold']}", "", "## Estado da decisão", "", "Em aberto. Esta fixture não sustenta uma escolha. A alternativa de teste limitado pode ser discutida como forma de aprendizado, sem recomendação empírica.", f"Gatilho de revisão: {report['review_trigger']}", "", "## Limites", ""])
    lines.extend(f"- {item}" for item in report["limits"])
    lines.extend(["", report["decision_boundary"], ""])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--question", help="uma fala de conversa; tema livre, sem recomendação fora da fixture")
    parser.add_argument("--turn", action="append", help="fala em sequência; repita para simular múltiplas voltas")
    parser.add_argument("--demo", action="store_true", help="executa conversa sintética com desvio de assunto e retomada")
    parser.add_argument("--fixture", type=Path, default=DEFAULT_FIXTURE, help="JSON local; deve estar marcado como sintético")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args(argv)
    try:
        fixture = load_fixture(args.fixture)
        if args.demo:
            turns = ["Devemos ampliar o horário de atendimento?", "E devo contratar uma pessoa para vendas?", "Voltando ao horário, devemos testar por quatro semanas?"]
        else:
            turns = args.turn or ([args.question] if args.question else [])
        if not turns or not any(turn.strip() for turn in turns):
            raise ValueError("informe uma fala não vazia com --question, --turn, ou --demo")
        transcript = process_turns(turns, fixture)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"Erro: {exc}", file=sys.stderr)
        return 2
    if args.format == "json":
        print(json.dumps(transcript, ensure_ascii=False, indent=2))
    else:
        for index, item in enumerate(transcript, start=1):
            print(f"## Volta {index}\n\n**Pessoa:** {markdown_text(item['user'])}\n\n**Facilitador:** {markdown_text(item['assistant'])}\n")
            if item["report"]:
                print(render_markdown(item["report"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
