---
sequence: 1
title: "Credit Risk Analysis"
layout: usecase
doc-status: Draft
category: Risk_Management_and_Compliance

description: "An agent that performs credit risk analysis for small business loan applications"
end_user: "Risk analyst, loan officer"
business_value: "Reduces loan approval times from days to hours while standardizing risk assessment"

related_risks:
  - ri-1
  - ri-4
  - ri-17
  - ri-19

related_mitigations:
  - mi-1
  - mi-4
  - mi-5
  - mi-26

data_classifications:
  - name: Customer_PII_Data
    data_types:
      - Credit applicant identity and contact information
      - Business ownership and structure details
  - name: Sensitive_Financial_Data
    data_types:
      - Individual credit application records and financial statements
      - Account balances, income, and liability data
      - Credit scores (input and agent-generated)
  - name: Internal_Proprietary_Data
    data_types:
      - Proprietary internal lending policies
      - Risk assessment models and scoring thresholds

data_handling_aspects:
  - Centralized
  - Privacy_Preserving

eu-ai-act_references:
  - c3-s2-a10

sr11-7_references:
  - overview
  - s2-dev
  - s3
  - s4-inventory

regulatory_concerns:
  - name: "ECOA / Fair Lending"
    url: "https://www.consumerfinance.gov/compliance/compliance-resources/other-applicable-requirements/equal-credit-opportunity-act/"
    jurisdiction: "US"

further_reading:
  - name: "Machine Learning in Credit Risk (Working Paper No. 1019)"
    url: "https://www.bis.org/publ/work1019.htm"
    source: "BIS"
  - name: "AI in Credit Underwriting"
    url: "https://www.accenture.com/us-en/insights/banking/credit-risk-ai"
    source: "Accenture"
---

## Description

The Credit Risk Analysis Agent processes small business loan applications by analyzing financial documents, market data, and internal lending policies. It generates standardized risk scores (1-5 scale) with comprehensive written justifications that reference source documents.

### Key Functions

- **Document Analysis**: Extracts financial metrics from uploaded PDFs (balance sheets, P&L statements, tax returns)
- **Policy Compliance**: Checks application against internal lending policies and regulatory requirements
- **Risk Scoring**: Generates a comprehensive risk score (1-5 scale) with confidence intervals
- **Justification**: Produces a detailed written summary explaining the rating with references to source documents

## Business Value

Credit risk assessment is a critical but manually intensive process in financial services. Traditional approaches require skilled analysts to review multiple documents, cross-reference policies, and produce consistent evaluations.

**Key Benefits:**
- **Efficiency**: Reduces loan approval times from 3-5 days to 2-4 hours
- **Consistency**: Standardizes risk assessment across the organization
- **Scalability**: Enables processing of higher application volumes
- **Bias Reduction**: Ensures systematic evaluation aligned with policies
- **Audit Trail**: Provides traceable justifications for regulatory compliance

## End Users

- **Primary**: Risk analysts and loan officers
- **Secondary**: Compliance teams for audit trails

## Data Sensitivity

This use case processes **Sensitive Financial Data** — data that can identify individuals or reveal sensitive business operations. All financial documents submitted for analysis must be processed within access-controlled, encrypted systems and must not be transmitted to third-party hosted models without appropriate data minimization controls.

## Regulatory Concerns

- **EU AI Act**: Classified as high-risk AI system (Article 6 - creditworthiness assessment)
- **SR 11-7**: Model Risk Management guidance applies
- **Fair Lending**: Must comply with ECOA and fair lending requirements

## AI Risks and Mitigations

**Accuracy and Hallucination:** Like all LLM-based systems, this agent is susceptible to [Hallucination and Inaccurate Outputs](/risks/ri-4_hallucination-and-inaccurate-outputs/), where it might generate confident but incorrect financial figures not present in source documents. This is particularly critical in credit risk assessment where incorrect ratings could result in bad loans or missed opportunities. Mitigation strategies include implementing strict citation requirements, using retrieval-augmented generation (RAG) with source attribution, and cross-validating extracted figures against structured data sources.

**Data Privacy:** Processing sensitive financial documents creates exposure to [Information Leaked To Hosted Model](/risks/ri-1_information-leaked-to-hosted-model/) if using third-party hosted LLMs. Customer PII, financial statements, and proprietary lending policies must be protected through careful model selection, data filtering, and potentially using self-hosted models for sensitive operations.

**Explainability:** Credit decisions require clear justification for regulatory compliance and customer transparency. The agent faces [Lack of Explainability](/risks/ri-17_lack-of-explainability/) challenges inherent to LLMs, necessitating comprehensive documentation of the reasoning process and references to specific source documents that support each rating.

**Data Quality:** Credit risk models depend on accurate, current financial data. [Data Quality and Drift](/risks/ri-19_data-quality-and-drift/) risks emerge from outdated information, inconsistent document formats, and changing business conditions that may not be reflected in training data or retrieval sources.

**Regulatory Compliance and Oversight:** This agent queries credit bureaus, calls scoring models, generates reports, and issues
adverse-action notices, touching applicant and co-applicant data across bureau APIs, core banking, and the document store. Each of those actions carries its own obligations, which is where [Regulatory Compliance and Oversight](/risks/ri-22_regulatory-compliance-and-oversight/) exposure builds up. Keeping a complete inventory of the agent's external actions
and mapping each one to the requirements it triggers keeps that exposure visible and managed. The adverse-action decision stays with a
human reviewer who confirms it before anything goes to the applicant.