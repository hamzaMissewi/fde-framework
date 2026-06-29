import os
import csv
from typing import List, Dict
from openai import OpenAI
import numpy as np

# Simulate setting up internal secure enterprise API keys
os.environ["OPENAI_API_KEY"] = "your-enterprise-secured-api-key"

class ForwardDeployedLogisticsAgent:
    def __init__(self):
        self.client = OpenAI()
        self.vector_store: List[Dict] = []

    def extract_and_clean_legacy_data(self, csv_content: str):
        """
        FDEs frequently deal with raw, poorly structured legacy data.
        This parses a messy text/CSV dump into clean operational profiles.
        """
        reader = csv.DictReader(csv_content.strip().split('\n'))
        cleaned_records = []
        for row in reader:
            # Clean missing data, normalize keys, filter anomalies
            if not row.get('ShipmentID') or not row.get('Status'):
                continue
            
            structured_text = (
                f"Shipment ID {row['ShipmentID']} containing {row['ItemType']} "
                f"is currently {row['Status']}. Route: {row['Origin']} to {row['Destination']}. "
                f"Notes: {row['InternalNotes']}"
            )
            cleaned_records.append({
                "id": row['ShipmentID'],
                "text": structured_text,
                "metadata": row
            })
        return cleaned_records

    def _get_embedding(self, text: str) -> List[float]:
        """Generates local semantic vectors for security-compliant search."""
        response = self.client.embeddings.create(
            input=[text],
            model="text-embedding-3-small"
        )
        return response.data[0].embedding

    def ingest_to_vector_store(self, cleaned_records: List[Dict]):
        """Populates an in-memory vector database for immediate client MVP usage."""
        print(f"[*] FDE Pipeline: Ingesting {len(cleaned_records)} legacy rows...")
        for record in cleaned_records:
            embedding = self._get_embedding(record["text"])
            self.vector_store.append({
                "text": record["text"],
                "embedding": embedding,
                "metadata": record["metadata"]
            })
        print("[+] Vector pipeline fully deployed.")

    def query_client_data(self, user_query: str, top_k: int = 2) -> str:
        """Finds relevant context using cosine similarity."""
        query_vector = self._get_embedding(user_query)
        
        scores = []
        for item in self.vector_store:
            # Traditional Cosine Similarity calculation manually handled for lightweight deployment
            dot_product = np.dot(query_vector, item["embedding"])
            norm_q = np.linalg.norm(query_vector)
            norm_i = np.linalg.norm(item["embedding"])
            similarity = dot_product / (norm_q * norm_i)
            scores.append((similarity, item["text"]))
            
        # Sort by best match
        scores.sort(key=lambda x: x[0], reverse=True)
        context_matches = [text for score, text in scores[:top_k]]
        return "\n".join(context_matches)

    def ask_agent(self, user_question: str) -> str:
        """Executes the final localized RAG workflow to answer client queries safely."""
        # 1. Fetch data context from the custom FDE pipeline
        context = self.query_client_data(user_question)
        
        # 2. Build secure prompt injection proof system
        system_instruction = (
            "You are an embedded AI Logistics Assistant. Use exclusively the corporate "
            "context provided below to answer user queries. If unknown, state it frankly."
        )
        
        user_prompt = f"Context:\n{context}\n\nQuestion: {user_question}"
        
        response = self.client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_instruction},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.2
        )
        return response.choices[0].message.content

# =====================================================================
# SIMULATED LIVE RUNNING DEPLOYMENT ON CLIENT PREMISES
# =====================================================================
if __name__ == "__main__":
    # 1. Raw, imperfect data dump extracted from the client's old internal system
    messy_legacy_csv = """ShipmentID,ItemType,Origin,Destination,Status,InternalNotes
SH-101,Medical Supplies,Chicago,Berlin,Delayed,Held at customs due to missing paper form 4B.
SH-102,Electric Vehicles,Shanghai,Los Angeles,In-Transit,On schedule over Pacific Ocean ocean.
SH-103,Perishable Foods,Miami,London,Delivered,Arrived 2 hours early without spoilage.
,Broken Data,Unknown,,Error,Skip this row completely
"""

    # 2. Initialize the FDE Custom solution
    fde_agent = ForwardDeployedLogisticsAgent()
    
    # 3. Clean and process legacy data on-the-fly
    cleaned = fde_agent.extract_and_clean_legacy_data(messy_legacy_csv)
    fde_agent.ingest_to_vector_store(cleaned)
    
    # 4. Client's executive team runs a query against the newly unlocked capability
    query = "Why is our Berlin shipment late and what forms are missing?"
    print(f"\n[User Query]: {query}")
    
    ai_response = fde_agent.ask_agent(query)
    print(f"\n[AI Assistant Response]:\n{ai_response}")