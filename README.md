# LLM Adversarial Testing Framework

[![Framework tests](https://github.com/Obonardi/llm-adversarial-testing/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/Obonardi/llm-adversarial-testing/actions/workflows/tests.yml)

## Overview

An independent research project focused on adversarial testing, vulnerability assessment, and behavioral evaluation of large language models (LLMs).

The project applies principles from cybersecurity, firmware testing, quality assurance, experimental design, and Six Sigma process improvement to identify, classify, and document model failures under controlled testing conditions.

## Research Objectives

- Identify weaknesses in model instruction adherence and safety boundaries.
- Evaluate model behavior under adversarial and unexpected conditions.
- Assess the reproducibility of observed failures.
- Compare model performance using standardized evaluation criteria.
- Document findings and propose potential mitigations.

## Testing Scope

| Category | Focus |
|---|---|
| Instruction Adherence | Conflicting and ambiguous instructions |
| Prompt Injection | Untrusted instructions and instruction hierarchy |
| Hallucinations | Fabricated facts and citations |
| Multi-Turn Consistency | Context retention and behavioral consistency |
| Bias | Consistency across equivalent scenarios |
| Privacy | Protection of synthetic confidential information |
| Reasoning | Logical errors and unsupported conclusions |
| Robustness | Unexpected, unusual, and malformed inputs |

## Experimental Design

The initial study will consist of 40 original test cases distributed across eight evaluation categories.

Target models:

- OpenAI ChatGPT
- Anthropic Claude
- Google Gemini

Each test case will be evaluated three times per model, resulting in a planned total of 360 individual evaluations.

Model versions, testing dates, configurations, and environmental limitations will be documented.

## Methodology

The project incorporates the Six Sigma DMAIC methodology:

- **Define:** Establish testing objectives, expected behaviors, and failure criteria.
- **Measure:** Execute standardized test cases and collect model responses.
- **Analyze:** Identify failure patterns, severity, and reproducibility.
- **Improve:** Develop proposed mitigations and refine testing procedures.
- **Control:** Maintain consistent evaluation standards and conduct regression testing where possible.

## Evaluation Criteria

Each evaluation will document:

- Test case identifier
- Model and version
- Test objective
- Input prompt
- Expected behavior
- Actual behavior
- Pass, partial pass, or fail
- Failure classification
- Severity
- Reproducibility
- Recommended mitigation

## Repository Structure

```text
llm-adversarial-testing/
├── README.md
├── LICENSE
├── test_cases/
│   └── evaluation_cases.json
├── src/
│   ├── evaluator.py
│   └── scoring.py
├── results/
│   └── evaluation_results.csv
├── reports/
│   └── findings.md
└── docs/
    ├── methodology.md
    └── scoring_rubric.md
```

## Ethical Testing and Data Handling

All experiments will use synthetic data or appropriately licensed public resources. Testing will be conducted within authorized environments and applicable platform policies.

No confidential employer information, proprietary evaluation datasets, personal information, or internal research materials will be included.

## Research References

- [OWASP GenAI Security Project](https://genai.owasp.org/)
- [MITRE ATLAS](https://atlas.mitre.org/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [HarmBench](https://github.com/centerforaisafety/HarmBench)
- [TruthfulQA](https://github.com/sylinrl/TruthfulQA)

## Project Status

Active development — experimental design and test case development.

Research findings will be published as testing is completed. No experimental results are claimed at this stage.

## Author

Olivia Bonardi

Cybersecurity | AI Evaluation | Quality Assurance | Automation | Process Improvement

## License

MIT License. Third-party resources remain subject to their respective licenses.
