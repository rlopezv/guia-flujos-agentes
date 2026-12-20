# Correspondencia con otros catálogos

| Revisado | Próxima revisión | Contenido volátil | Estado |
|---|---|---|---|
| 20 de diciembre de 2026 | marzo de 2027 | Nombres y organización de los catálogos externos, que sus autores actualizan | Estable |

Los patrones y elementos de esta guía no son nuevos: reorganizan lo que describen otros catálogos. Esta página relaciona cada código con los nombres que usan esos marcos, para quien llega con otro vocabulario y para reconocer el origen de cada idea.

> [!NOTE]
> Un mismo nombre puede significar cosas distintas según el catálogo. *Swarm* se basa en *handoff* entre pares en LangGraph y en colaboración iterativa entre agentes en Google. En Microsoft, *handoff* incluye *routing*. Por eso la guía usa códigos.

> [!NOTE]
> *Building effective agents* lleva ahora una nota de Anthropic: buena parte de las herramientas que describe ha cambiado desde diciembre de 2024, y remite a su artículo sobre Claude Managed Agents y a la documentación de Managed Agents. Los patrones P1–P7 siguen siendo válidos como formas de flujo; lo que ha cambiado son las herramientas para construirlos.

## Patrones

| Guía | Anthropic | OpenAI | Microsoft | Google | LangGraph | Andrew Ng | Liu et al. |
|---|---|---|---|---|---|---|---|
| **P1** Llamada aumentada | *Augmented LLM* | Agente único | Llamada directa al modelo | *Single-agent system* | — | *Tool use* | RAG |
| **P2** *Prompt chaining* | *Prompt chaining* | — | *Sequential* | *Sequential* | — | — | — |
| **P3** *Routing* | *Routing* | — | Despachador determinista (contrapunto de *handoff*) | *Coordinator / dispatcher* | *Router* | — | — |
| **P4** Paralelización | *Parallelization* (*sectioning*, *voting*) | — | *Concurrent* | *Parallel* | — | — | *Voting-based cooperation* |
| **P5** Orquestador–trabajadores | *Orchestrator-workers* | *Manager* (agentes como herramientas) | *Magentic* (variante con libro de tareas) | *Coordinator*; *hierarchical task decomposition* (variante jerárquica) | *Supervisor*; *hierarchical* | *Planning*; *multi-agent collaboration* | *Role-based cooperation*; generadores de planes |
| **P6** Evaluador–optimizador | *Evaluator-optimizer* | — | *Maker-checker* (variante de *group chat*) | *Review and critique*; *iterative refinement*; *loop* | — | *Reflection* | *Self-*, *cross-* y *human reflection* |
| **P7** Agente autónomo | *Agents* | Agente único con bucle de ejecución | Agente único con herramientas | *Single-agent system*; *ReAct* | Agente ReAct | *Tool use* + *planning* | — |
| **P8** *Handoff* entre pares | — | Patrón descentralizado (*handoffs*) | *Handoff* | — | *Network*; *swarm* | *Multi-agent collaboration* | — |
| **P9** Deliberación en grupo | — | — | *Group chat* | *Swarm* | — | *Multi-agent collaboration* | *Debate-based cooperation* |

## Elementos

| Guía | Equivalentes en otros catálogos |
|---|---|
| **M3** Bucle agéntico | *ReAct* (Google); bucle de ejecución del agente (OpenAI) |
| **S2** Recuperación documental | *Retrieval augmented generation* (Liu et al.) |
| **H1**, **H2** Herramientas y conectores | *Tool use* (Ng); *tool/agent registry* y *agent adapter* (Liu et al.) |
| **O3** Disparadores | Agentes ambientales: escuchan un flujo de eventos (LangChain). Su uso típico es A8 |
| **O4** Intervención humana | *Human-in-the-loop* (Google); modos notificar, preguntar y revisar (LangChain); *human reflection* (Liu et al.) |
| **G1**, **O2** Permisos y hooks | *Guardrails* (OpenAI); *multimodal guardrails* (Liu et al.) |
| **G2** *Evals* | *Agent evaluator* (Liu et al.) |

## Arquetipos

Los arquetipos son propios de esta guía y clasifican por **lo que produce** el flujo. Otros catálogos de casos de uso clasifican por **a quién sirve** el agente. Es otro eje y sirve para comprobar la cobertura: el catálogo público de casos de Google Cloud agrupa en seis tipos de agente. La correspondencia es orientativa, no exclusiva: en la muestra V6, los casos de agente de empleado también incluyeron los arquetipos A1, A5, A6, A8 y A10.

| Tipo de agente (Google Cloud) | Arquetipos que lo cubren |
|---|---|
| Cliente | A11, A1 |
| Empleado | A1, A2, A3, A5, A6, A8, A10, A11 |
| Creativo | A2 |
| Código | A9, A7 |
| Datos | A5, A8, A10 |
| Seguridad | A8 (detectar), A1 (clasificar alertas), A4, pasarela de control |

## Lo que la guía no recoge como patrón

- **Planificación con varios caminos o búsqueda en árbol.** Liu et al. distinguen generadores de un camino y de varios. La guía los trata como variantes internas de P5 y P7: no cambian la forma del flujo para quien lo diseña.
- **Aclaración del objetivo.** Los *goal creators* de Liu et al. se cubren con el paso 1 del método en el diseño y con el modo *preguntar* de O4 durante la ejecución.
- **Optimización de prompts.** Es trabajo sobre M2 y S3, no un patrón de flujo.

## Fuentes

- Anthropic, [*Building effective agents*](https://www.anthropic.com/engineering/building-effective-agents), diciembre de 2024, con nota de actualización consultada en diciembre de 2026, y [*Managed Agents*](https://platform.claude.com/docs/en/managed-agents/overview) (documentación).
- OpenAI, [*A practical guide to building agents*](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf), abril de 2025, y la [guía de orquestación del Agents SDK](https://developers.openai.com/api/docs/guides/agents/orchestration).
- Microsoft, [*AI agent orchestration patterns*](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns), Azure Architecture Center.
- Google Cloud, [*Choose a design pattern for your agentic AI system*](https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system), y [*Developer's guide to multi-agent patterns in ADK*](https://developers.googleblog.com/developers-guide-to-multi-agent-patterns-in-adk/), diciembre de 2025.
- LangChain, [*Multi-agent*](https://docs.langchain.com/oss/python/multi-agent) (documentación de LangGraph) e [*Introducing ambient agents*](https://blog.langchain.com/introducing-ambient-agents), enero de 2025.
- Andrew Ng, [*Agentic Design Patterns Part 1*](https://www.deeplearning.ai/the-batch/how-agents-can-improve-llm-performance/), The Batch, marzo de 2024, y las cuatro entregas que la siguen.
- Liu, Lo, Lu et al., [*Agent Design Pattern Catalogue: A Collection of Architectural Patterns for Foundation Model based Agents*](https://arxiv.org/abs/2405.10467), CSIRO Data61, 2024.
- Google Cloud, [*Real-world gen AI use cases from the world's leading organizations*](https://blog.google/products/google-cloud/gen-ai-business-use-cases/), actualizado en abril de 2026.

---

<!-- navegación -->
[← Buenas prácticas y antipatrones](12-antipatrones.md) · [Índice](../index.md) · [Costes y latencia →](14-costes.md)
