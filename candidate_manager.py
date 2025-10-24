# candidate_manager.py
import os
import json
from datetime import datetime
from utils import load_json_data, save_json_data, get_next_id, save_id

class CandidateManager:
    def __init__(self):
        self.data_file = "candidates_data.json"
        self.id_file = "candidate_ids.txt"
    
    def register_candidate(self, name: str, party: str) -> dict:
        if not name.strip() or not party.strip():
            return {"error": "Both candidate name and party are required."}
        
        candidate_id = get_next_id(self.id_file)
        
        new_candidate = {
            "candidate_id": candidate_id,
            "name": name.strip(),
            "party": party.strip(),
            "votes": 0,
            "registration_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        candidates = load_json_data(self.data_file)
        candidates.append(new_candidate)
        save_json_data(self.data_file, candidates)
        save_id(self.id_file, candidate_id)
        
        return new_candidate
    
    def get_candidate(self, candidate_id: int) -> dict:
        candidates = load_json_data(self.data_file)
        candidate = next((c for c in candidates if c["candidate_id"] == candidate_id), None)
        
        if candidate:
            return candidate
        return {"error": f"Candidate with ID {candidate_id} was not found."}
    
    def list_all_candidates(self) -> dict:
        candidates = load_json_data(self.data_file)
        if not candidates:
            return {"error": "No candidates registered yet."}
        return {"candidates": candidates}
    
    def update_candidate(self, candidate_id: int, name: str, party: str) -> dict:
        if not name.strip() or not party.strip():
            return {"error": "Both candidate name and party are required."}
        
        candidates = load_json_data(self.data_file)
        candidate = next((c for c in candidates if c["candidate_id"] == candidate_id), None)
        
        if not candidate:
            return {"error": f"Candidate with ID {candidate_id} not found."}
        
        candidate["name"] = name.strip()
        candidate["party"] = party.strip()
        candidate["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        save_json_data(self.data_file, candidates)
        return {"success": "Candidate information updated successfully."}
    
    def delete_candidate(self, candidate_id: int) -> dict:
        candidates = load_json_data(self.data_file)
        initial_count = len(candidates)
        
        candidates = [c for c in candidates if c["candidate_id"] != candidate_id]
        
        if len(candidates) == initial_count:
            return {"error": f"Candidate with ID {candidate_id} not found."}
        
        save_json_data(self.data_file, candidates)
        return {"success": f"Candidate with ID {candidate_id} deleted successfully."}
