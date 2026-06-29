"""Logistics RAG agent: ingests messy CSV shipment data and answers queries via RAG."""

from fde.scenarios import registry

registry.register("logistics", "Logistics RAG agent using CSV data")

from fde.scenarios.logistics.agent import run

__all__ = ["run"]
