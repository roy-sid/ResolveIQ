# ResolveIQ

## Overview

ResolveIQ is a version-aware AI incident diagnosis engine for developer-facing APIs.

It accepts an incident or support ticket, retrieves relevant documentation and changelogs that were valid for the affected API version and incident date, and generates an evidence-backed diagnosis with citations.

When the available evidence is insufficient or contradictory, the system should abstain from providing a definitive diagnosis and recommend escalation.

## Problem Statement

Traditional RAG systems can retrieve semantically relevant documentation without necessarily considering whether that documentation was applicable when an incident occurred.

This creates a risk of diagnosing historical incidents using documentation that was introduced later or had already expired.

ResolveIQ addresses this problem by incorporating temporal validity into the retrieval process.

## Core Objectives

- Retrieve documentation relevant to the incident.
- Respect API version and incident-date constraints.
- Exclude evidence outside its validity period.
- Generate structured, evidence-grounded diagnoses.
- Provide verifiable citations.
- Abstain when evidence is insufficient or contradictory.

## Planned Technology Stack

- **Language:** Python 3.12+
- **API framework:** FastAPI
- **Validation:** Pydantic v2
- **Database:** PostgreSQL with pgvector
- **ORM:** SQLAlchemy 2.0
- **Migrations:** Alembic
- **AI orchestration:** LangChain
- **Testing:** Pytest
- **Containerisation:** Docker and Docker Compose
- **Version control:** Git and GitHub

LLM provider, embedding provider and deployment platform are yet to be finalised.

## Planned Architecture

1. **Ingestion:** Load documentation and changelogs, extract content, create chunks and attach metadata.
2. **Embedding and storage:** Generate embeddings and store chunks, vectors and metadata in PostgreSQL with pgvector.
3. **Retrieval:** Retrieve relevant evidence using semantic similarity and temporal metadata filtering.
4. **Diagnosis:** Generate a structured diagnosis from retrieved evidence.
5. **Evidence validation:** Validate citations and assess evidence sufficiency.
6. **Abstention:** Avoid definitive conclusions when evidence is inadequate or contradictory.
7. **API layer:** Expose the diagnosis workflow through FastAPI.

## Development Roadmap

### Phase 1 — Working MVP (Week 1)

- Project foundation and repository setup.
- Documentation corpus selection and ingestion.
- Chunking, metadata and embeddings.
- PostgreSQL and pgvector integration.
- Version-aware and date-aware retrieval.
- Structured diagnosis with citations.
- Basic abstention logic.
- FastAPI endpoint.
- Dockerisation and deployment.
- Initial README and setup instructions.

### Phase 2 — Evidence Reliability and Temporal Intelligence

- Bitemporal data modelling.
- Simulated historical ingestion and as-of replay.
- Document supersession tracking.
- Expired and superseded evidence detection.
- Contradiction detection.
- Citation validation.
- More robust abstention and escalation.
- Audit trail.

### Phase 3 — Retrieval and Diagnosis Quality

- Hybrid BM25 and vector retrieval.
- Reranking.
- Retrieval relevance evaluation.
- Diagnosis correctness evaluation.
- Citation accuracy evaluation.
- Temporal correctness evaluation.
- Correct and false abstention evaluation.
- Baseline comparison.
- Latency and cost tracking.

### Phase 4 — Production Hardening

- Authentication and JWT.
- Role-based access control.
- Background ingestion jobs.
- Idempotency.
- Structured logging.
- Rate limiting.
- Security hardening.
- Automated testing and CI/CD.
- Monitoring.

### Phase 5 — Advanced Capabilities

- Multi-source documentation ingestion.
- Support for multiple API providers.
- Improved version and date resolution.
- Historical incident search.
- Human feedback and correction workflow.
- Advanced diagnosis analytics and evaluation.

## Current Implementation Status

**Not yet verified.**

The project repository and implementation have not yet been established in this development workflow.

All architecture, features and roadmap items above are planned. No functionality should be considered implemented or tested until supported by actual code and verification output.