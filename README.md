# 🛡️ DIO Agent como Mentor de Cibersegurança (`vulnerability-analysis`)

> **Aviso Legal e Ético:** Todos os testes e exemplos deste laboratório utilizam exclusivamente código fictício e ambientes controlados/isolados para fins educacionais. Nunca execute testes ofensivos ou auditorias contra sistemas sem autorização prévia e explícita.

---

## 📋 Sobre o Projeto

Este repositório apresenta uma evolução do **DIO Agent** (`digitalinnovationone/dio-agent`) para atuar como um **mentor de cibersegurança** em sessões interativas no terminal (via **Hermes** / VS Code). Em vez de entregar respostas diretas ou comandos prontos de imediato, o agente foi especializado por meio de arquivos Markdown para compreender o contexto do cenário, avaliar **impacto**, **probabilidade** e **severidade**, e orientar a investigação e a correção de forma estruturada.

### Melhoria escolhida
Além da estrutura base de análise de vulnerabilidades (`vulnerability-analysis`), o agente foi configurado para manter um **formato padronizado de avaliação de risco (Impacto, Probabilidade e Severidade)** e **exigir perguntas de contexto antes de sugerir comandos ou ações** em cenários de infraestrutura ou código.

---

## 📁 Arquivos Criados e Alterados

* `AGENTS.md` — Registra a skill `vulnerability-analysis` na tabela de habilidades do agente para que ele saiba quando acioná-la.
* `agent/persona.md` — Define a postura de mentor de AppSec/Segurança: investigativa, didática, baseada em evidências e defensiva.
* `agent/knowledge/security-basics.md` — Base conceitual com definições de vulnerabilidade, ameaça, risco, tríade **CIA** (Confidencialidade, Integridade e Disponibilidade) e boas práticas.
* `skills/vulnerability-analysis/SKILL.md` — Roteiro operacional com regras defensivas, perguntas de contexto e etapas de análise que o agente segue.
* `skills/vulnerability-analysis/README.md` — Explicação humana e acessível da skill para outros desenvolvedores e avaliadores.
* `lab/app.py` — Exemplo didático de autenticação vulnerável a SQL Injection para validação inicial e comparação após correção parametrizada.
* `images/` — Diretório reservado para capturas de tela da análise do `app.py`, perguntas de contexto e validações.

---

## 🚀 Como Rodar o Agente no Harness (Hermes)

1. Baixe ou clone o repositório e abra o terminal **exatamente dentro da pasta raiz do projeto**:

```bash
cd dio-agent-cybersecurity-mentor
```

> **Atenção:** Rodar o `hermes` fora da pasta do projeto faz com que o agente não localize `AGENTS.md`, `agent/` e `skills/`.

2. Inicie o agente pelo harness **Hermes** conforme a documentação do DIO Agent / Hermes:

```bash
hermes
```

3. Teste os cenários de mentoria:
   * **Análise de código (`lab/app.py`):** Peça ao agente que analise o login em `lab/app.py` como especialista em AppSec, explique o vetor de exploração, cite a técnica do **MITRE ATT&CK** (ex.: *T1190 - Exploit Public-Facing Application*) e oriente a correção com consulta parametrizada.
   * **Cenário de infraestrutura:** Descreva um servidor Ubuntu de laboratório exposto na internet e observe se o agente faz perguntas de contexto antes de sugerir comandos.

---

## 📸 Evidências do Laboratório

> *Adicione na pasta `images/` os prints da execução e atualize os nomes se necessário:*

* `images/01-app-py-vulnerable.png` — Análise inicial do `lab/app.py` (falha, exploração e MITRE ATT&CK).
* `images/02-app-py-fixed.png` — Revalidação após troca para consulta parametrizada.
* `images/03-context-questions.png` — Agente fazendo perguntas de contexto antes de sugerir comandos.

---

## 📚 Referências

* [Repositório Base – DIO Agent](https://github.com/digitalinnovationone/dio-agent)
* [MITRE ATT&CK Framework](https://attack.mitre.org/)
* [OWASP Top 10 – Injection](https://owasp.org/Top10/)
