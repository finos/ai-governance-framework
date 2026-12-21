---
sequence: 5
title: System Acceptance Testing
layout: mitigation
doc-status: Approved-Specification
type: PREV
domain: evaluation
iso-42001_references:
  - A-6-2-4  # ISO 42001: AI system verification and validation
  - A-6-2-5  # ISO 42001: AI system deployment
  - A-6-2-6  # ISO 42001: AI system operation and monitoring
eu-ai-act_references:
  - c3-s2-a9   # III.S2.A9: Risk Management System
  - c3-s2-a15  # III.S2.A15: Accuracy, Robustness and Cybersecurity
  - c9-s1-a72  # IX.S1.A72: Post-Market Monitoring by Providers
nist-sp-800-53r5_references:
  - ca-2   # CA-2 Control Assessments
  - ca-6   # CA-6 Authorization
  - cm-4   # CM-4 Impact Analyses
  - sa-4   # SA-4 Acquisition Process
  - sa-11  # SA-11 Developer Testing And Evaluation
  - si-2   # SI-2 Flaw Remediation
  - si-6   # SI-6 Security And Privacy Function Verification
mitigates:
  - ri-4   # Hallucination and Inaccurate Outputs
  - ri-5   # Foundation Model Versioning
  - ri-6   # Non-Deterministic Behaviour
  - ri-14  # Inadequate System Alignment
  - ri-16  # Bias and Discrimination
  - ri-18  # Model Overreach / Expanded Use
  - ri-19  # Data Quality and Drift
  - ri-22  # Regulatory Compliance and Oversight
related_mitigations:
  - mi-15  # Using Large Language Models for Automated Evaluation (LLM-as-a-Judge)
  - mi-11  # Human Feedback Loop for AI Systems
  - mi-10  # AI Model Version Pinning
  - mi-4   # AI System Observability
iosco-supervisory-toolkit_references:
  - t3-6  # Table 3.6: AI Model Validation, Testing and Monitoring
  - t4-1  # Table 4.1: Assessment of Risk-Proportionate Controls
uk-regulations_references:
  - pra-ss1-23-mrm  # PRA SS1/23: Model risk management principles for banks
canada-regulations_references:
  - osfi-e23-2027-p3-4  # OSFI E-23 (2027) Principle 3.4: Independent Assessment of Conceptual Soundness and Performance
  - osfi-e23-2027-p3-6  # OSFI E-23 (2027) Principle 3.6: Monitoring and Decommissioning Standards
---

## Purpose

System Acceptance Testing (SAT) for AI systems is a crucial validation phase within a financial institution. Its primary goal is to **confirm that a developed AI solution rigorously meets all agreed-upon business and user requirements**, functions as intended from an end-user perspective, and is **fit for its designated purpose before being deployed** into any live operational environment. This testing focuses on the user's viewpoint and verifies the system's overall operational readiness, including its alignment with risk and compliance standards.

Acceptance is a judgement about one system, on the data it was tested with, for the use it was tested for. Steps 7 and 8 below cover what keeps that judgement sound: review by people independent of the build team, and monitoring after deployment that the system still meets the criteria it was accepted against.

---

## Key Principles

System Acceptance Testing for AI systems shares similarities with traditional software testing but includes unique considerations:

1. **Variability in AI Outputs:** LLM-based applications exhibit variability in their output, where the same response could be phrased differently despite exactly the same preconditions. The acceptance criteria needs to accommodate this variability, using techniques to validate a given response contains (or excludes) certain information, rather than expecting an exact match.

2. **Quality Thresholds vs. Binary Pass/Fail:** For non-AI systems often the goal is to achieve a 100% pass rate for test cases. Whereas for LLM-based applications, it is likely that lower pass rate is acceptable. The overall quality of the system is considered a sliding scale rather than a fixed bar.

---

## Implementation Guidance

Effective System Acceptance Testing for AI systems in the financial services sector should be a structured process that includes the following key activities:

### 1. Establishing Clear and Comprehensive Acceptance Criteria
* **Action:** Before testing begins, collaborate with all relevant stakeholders – including business owners, end-users, AI development teams, operations, risk management, compliance, and information security – to define, document, and agree upon clear, measurable, and testable acceptance criteria.
* **Considerations for Criteria:**
    * **Functional Integrity:** Does the AI system accurately and reliably perform the specific tasks and functions it was designed for? (e.g., verify accuracy rates for fraud detection models, precision in credit risk assessments, or effectiveness in customer query resolution).
    * **Performance and Scalability:** Does the system operate efficiently within defined performance benchmarks (e.g., processing speed, response times, resource utilization) and can it scale as anticipated?
    * **Security and Access Control:** Are data protection measures robust, access controls correctly implemented according to the principle of least privilege, and are audit trails comprehensive and accurate?
    * **Ethical AI Principles & Responsible AI:** For AI systems, especially those influencing critical decisions or customer interactions, do the outputs align with the institution's commitment to fairness, transparency, and explainability? This includes verifying bias detection and mitigation measures and ensuring outcomes are justifiable.
    * **Usability and User Experience (UX):** Is the system intuitive, accessible, and easy for the intended users to operate effectively and efficiently?
    * **Regulatory Compliance and Policy Adherence:** Does the system's operation and data handling comply with all relevant financial regulations (e.g., data privacy, consumer protection) and internal governance policies?
    * **Resilience and Error Handling:** How does the system behave under stress, with invalid inputs, or in failure scenarios? Are error messages clear and actionable?

### 2. Preparing a Representative Test Environment and Data
* **Action:** Conduct SAT in a dedicated test environment that mirrors the intended production environment as closely as possible in terms of infrastructure, configurations, and dependencies.
* **Test Data:** Utilize comprehensive, high-quality test datasets that are representative of the data the AI system will encounter in real-world operations. This should include:
    * Normal operational scenarios.
    * Boundary conditions and edge cases.
    * Diverse demographic data to test for fairness and bias, where applicable.
    * Potentially, sanitized or synthetic data that mimics production characteristics for specific security or adversarial testing scenarios.

### 3. Ensuring Active User Involvement
* **Action:** Actively involve actual end-users, or designated representatives who understand the business processes, in the execution of test cases and the validation of results.
* **Rationale:** Their hands-on participation and feedback are paramount to confirming that the system genuinely meets practical business needs and usability expectations.

### 4. Systematic Test Execution and Rigorous Documentation
* **Action:** Execute test cases methodically according to a predefined test plan, ensuring all acceptance criteria are covered.
* **Documentation:** Maintain meticulous records of all testing activities:
    * Test cases executed with their respective outcomes (pass/fail).
    * Detailed evidence for each test (e.g., screenshots, logs, output files).
    * Any deviations from expected results or issues encountered.
    * Clear traceability linking requirements to test cases and their results.

### 5. Managing Issues and Validating Resolutions
* **Action:** Implement a formal process for reporting, prioritizing, tracking, and resolving any defects, gaps, or issues identified during SAT.
* **Resolution:** Ensure that all critical and high-priority issues are satisfactorily addressed, re-tested, and validated before granting system acceptance.

### 6. Obtaining Formal Acceptance and Sign-off
* **Action:** Secure a formal, documented sign-off from the designated business owner(s) and other key stakeholders (e.g., Head of Risk, CISO delegate where appropriate).
* **Significance:** This sign-off confirms that the AI system has successfully met all acceptance criteria and is approved for deployment, acknowledging any accepted risks or limitations.

### 7. Independent Validation
* **Action:** Have the system reviewed by people who did not build it and do not report to the team that owns it, for example a second-line risk function or an objective third party. Their conclusions feed the sign-off in step 6; the step is listed separately because a different party performs it.
* **Depth:** Scale the review to the system's materiality. For a low-impact internal tool, a review of the test plan, the evidence and the stated limitations may be enough. Where outputs feed credit, trading, pricing or customer decisions, the validator should rerun a sample of the tests, add cases of their own, and probe failure modes the builders did not test.
* **What the Validator Assesses:** Whether the criteria agreed in step 1 are adequate for the intended use, not only whether the system met them. That includes whether the evaluation set resembles production inputs, whether thresholds were fixed before results were seen, how any automated grader was calibrated (`mi-15`), and whether the stated limitations match what testing showed.
* **Outcome:** The validator records findings, any conditions or limits on use, and the date or event that triggers the next review. Findings the validator rates as blocking are resolved before sign-off.
* **Why Independence:** A team checking its own system tends to test what it designed for. In the UK and Canada, bank supervisors expect model validation to be independent of development and apply that expectation to models built with AI and machine learning techniques ([PRA SS1/23](https://www.bankofengland.co.uk/prudential-regulation/publication/2023/may/model-risk-management-principles-for-banks-ss), Principle 4; [OSFI Guideline E-23](https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/guideline-e-23-model-risk-management-2027), Principle 3.4).

### 8. Monitoring Against the Accepted Criteria After Deployment
Acceptance holds for the system, data and use that were tested. Once the system is live, keep checking it against the criteria it was accepted against, using the telemetry collected under `mi-4`.

* **Owner and Cadence:** Name an owner for each monitored criterion, with authority to escalate, and set how often each is checked according to the system's materiality.
* **Sampled Evaluation:** For a non-deterministic system (`ri-6`), rerunning a test and comparing outputs proves little. Grade a random sample of production outputs on a fixed schedule against the rubrics agreed in step 1, and treat the share that fails as an estimate with a confidence interval rather than a single number. Choose a sample large enough that the interval can tell an acceptable failure rate from an unacceptable one.
* **Breach Rules Stated in Advance:** Before monitoring starts, write down what counts as a breach and what follows from one. A single poor sample can be chance. A failure count that would be improbable if the accepted rate still held, or a run of samples close to the limit, is a signal. Market risk backtesting offers a tested template: the Basel Committee's framework sorts results into green, yellow and red zones by how probable the observed number of exceptions would be if the model were accurate ([BCBS, 1996](https://www.bis.org/publications/199601-standards-supervisory-framework-use-backtesting-conjunction-internal-models-approach-market-risk-capital.pdf)).
* **Revalidation Triggers:** Send the system back through testing and independent validation (steps 4 to 7) when the underlying model or its version changes (`ri-5`, `mi-10`), when inputs or outputs drift materially (`ri-19`), when it is used beyond its approved scope (`ri-18`), when a breach rule fires, or when its scheduled review date arrives.
* **Records:** Keep sample results, breaches, decisions and revalidation outcomes with the original acceptance record, so a later reviewer can follow the system's history against one versioned set of criteria.
* **Illustration:** An assistant that drafts summaries of credit memos for analysts is accepted with a factual error rate of no more than 2% on the step 1 rubric. Each month, 200 production summaries are sampled and graded. If the true rate were still 2%, eight or more failures in 200 would be expected in fewer than one month in twenty, so eight is recorded in advance as a breach. Two breaches in a quarter, or a change to the underlying model, sends the system back for revalidation.

---
## Example: RAG-based Chat Application Testing

For example, a test harness for a RAG-based chat application would likely require a test data store which contains known 'facts'. The test suite would comprise a number of test cases covering a wide variety of questions and responses, where the test framework asserts the factual accuracy of the response from the system under test. The suite should also include test cases that explore the various failure modes of this system, exploring bias, prompt injection, hallucination and more.

System Acceptance Testing is a highly effective control for understanding the overall quality of an LLM-based application. While the system is under development it quantifies quality, allowing for more effective and efficient development. And when the system becomes ready for production it allows risks to be quantified.

---

## Importance and Benefits

System Acceptance Testing provides critical value for financial institutions:

* **Risk Mitigation:** Identifies and mitigates operational and reputational risks before deployment
* **Compliance Assurance:** Provides documented evidence of thorough vetting for regulatory requirements
* **User Confidence:** Builds trust through stakeholder involvement in validation processes
* **Cost Prevention:** Prevents expensive post-deployment failures and remediation efforts
* **Quality Assurance:** Ensures AI systems meet business objectives and performance standards

---

## Additional Resources

* [GitHub - openai/evals: Evals is a framework for evaluating LLMs and LLM systems, and an open-source registry of benchmarks.](https://github.com/openai/evals)
* [Evaluation / LangChain](https://python.langchain.com/v0.1/docs/guides/productionization/evaluation/)
* [Promptfoo](https://www.promptfoo.dev/)
* [Inspect](https://inspect.ai-safety-institute.org.uk/)
