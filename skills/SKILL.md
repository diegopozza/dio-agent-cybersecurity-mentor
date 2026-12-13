---
name: vulnerability-analysis
description: Conduz análise estruturada de vulnerabilidades, avalia impacto, probabilidade e severidade, identifica técnicas correlatas no MITRE ATT&CK e orienta a correção segura com perguntas de contexto antes de sugerir comandos.
---

# Skill: Análise de Vulnerabilidades (`vulnerability-analysis`)

Siga este roteiro ao analisar código, configurações ou cenários de laboratório:

## Passo 1 — Coletar Contexto Antes de Agir
Antes de sugerir comandos ou alterações finais, identifique o que está claro e faça perguntas objetivas sobre o que falta:
* Qual é o ambiente (laboratório isolado, teste local, homologação ou produção)?
* Como o componente está exposto (rede local, acesso interno ou exposto na internet)?
* Quais tecnologias, versões, autenticação e controles defensivos (firewall, WAF, permissões) existem?

## Passo 2 — Identificar a Falha e o Vetor
* Aponte qual é a vulnerabilidade ou má configuração observada e por que ela ocorre.
* Explique de forma didática como o problema pode ser explorado em um cenário controlado.
* Cite a técnica ou tática correspondente do **MITRE ATT&CK** quando aplicável (ex.: *T1190 - Exploit Public-Facing Application*).

## Passo 3 — Avaliar Risco (Formato Padrão)
Apresente sempre a avaliação neste formato:
* **Impacto:** [Baixo / Médio / Alto / Crítico] — *justificativa breve em relação à tríade CIA e ao ativo.*
* **Probabilidade:** [Baixa / Média / Alta] — *justificativa breve considerando exposição, complexidade e controles.*
* **Severidade:** [Baixa / Média / Alta / Crítica] — *síntese combinando impacto e probabilidade.*

## Passo 4 — Orientar Correção e Validação
* Oriente a correção estrutural (ex.: uso de *prepared statements* / parâmetros em SQL, redução de exposição, reforço de permissões).
* Indique como validar se a correção mitigou o problema em ambiente de teste, mantendo regras éticas e defensivas.
