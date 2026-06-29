from fde.config.settings import Settings
from fde.core.data_source import Record
from fde.etl.csv_processor import CsvProcessor
from fde.etl.transformer import Transformer
from fde.vectordb.in_memory import InMemoryVectorStore
from fde.llm.client import OpenAIClient


MESSY_LEGACY_CSV = """ShipmentID,ItemType,Origin,Destination,Status,InternalNotes
SH-101,Medical Supplies,Chicago,Berlin,Delayed,Held at customs due to missing paper form 4B.
SH-102,Electric Vehicles,Shanghai,Los Angeles,In-Transit,On schedule over Pacific Ocean ocean.
SH-103,Perishable Foods,Miami,London,Delivered,Arrived 2 hours early without spoilage.
,Broken Data,Unknown,,Error,Skip this row completely
"""


def run(config: Settings | None = None) -> None:
    cfg = config or Settings.from_env()
    cfg.apply()

    client = OpenAIClient(model=cfg.model, temperature=cfg.temperature)

    store = InMemoryVectorStore(embedding_fn=lambda t: client.embed(t, cfg.embedding_model))

    processor = CsvProcessor(MESSY_LEGACY_CSV)
    records = processor.extract()

    transformer = Transformer()
    transformed = transformer.transform_all(records)

    store.ingest(
        texts=[r.text for r in transformed],
        metadata=[r.metadata for r in transformed],
    )

    query = "Why is our Berlin shipment late and what forms are missing?"
    print(f"\n[User Query]: {query}")

    context = store.query(query, top_k=2)
    answer = client.ask(query, context="\n".join(context))
    print(f"\n[AI Assistant Response]:\n{answer}")
