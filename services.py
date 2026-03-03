import httpx
import asyncio
from tenacity import retry, stop_after_attempt, wait_exponential
from app.schemas import RawData, IntegrityReport, DataSummary

@retry(wait=wait_exponential(multiplier=1, min=2, max=10), stop=stop_after_attempt(3))
async def fetch_external_data():
    # Simulando dados externos
    return [
        {"id": 1, "value": 10.5, "category": "A"},
        {"id": 2, "value": 20.0, "category": "B"},
        {"id": 3, "value": -5.0, "category": "A"} 
    ]

def apply_business_logic(raw_list: list, category_filter: str = None):
    valid_items, errors = [], []
    for item in raw_list:
        try:
            obj = RawData(**item)
            if category_filter and obj.category != category_filter: continue
            valid_items.append(obj)
        except Exception as e: errors.append(str(e))
    
    avg = sum(d.value for d in valid_items) / len(valid_items) if valid_items else 0
    report = IntegrityReport(is_valid=len(errors) == 0, errors=errors, 
                             numeric_sanity=not any(item.value < 0 for item in valid_items))
    return DataSummary(count=len(valid_items), average=avg, integrity=report)