# voter_manager.py
import os
import json
from datetime import datetime
from utils import load_json_data, save_json_data, get_next_id, save_id

class VoterManager:
    def __init__(self):
        self.data_file = "voter_data.json"
        self.id_file = "voter_ids.txt"
    
    def register_voter(self, name: str, age: int) -> dict:
        if age < 18:
            return {"error": "Age must be at least 18 years old to register."}
        
        voter_id = get_next_id(self.id_file)
        
        new_voter = {
            "voter_id": voter_id,
            "name": name.strip(),
            "age": age,
            "registration_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        voters = load_json_data(self.data_file)
        voters.append(new_voter)
        save_json_data(self.data_file, voters)
        save_id(self.id_file, voter_id)
        
        return new_voter
    
    def get_voter(self, voter_id: int) -> dict:
        voters = load_json_data(self.data_file)
        voter = next((v for v in voters if v["voter_id"] == voter_id), None)
        
        if voter:
            return voter
        return {"error": f"Voter with ID {voter_id} was not found."}
    
    def update_voter(self, voter_id: int, name: str, age: int) -> dict:
        if age < 18:
            return {"error": "Age must be at least 18 years old."}
        
        voters = load_json_data(self.data_file)
        voter = next((v for v in voters if v["voter_id"] == voter_id), None)
        
        if not voter:
            return {"error": f"Voter with ID {voter_id} not found."}
        
        voter["name"] = name.strip()
        voter["age"] = age
        voter["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        save_json_data(self.data_file, voters)
        return {"success": "Voter information updated successfully."}
    
    def delete_voter(self, voter_id: int) -> dict:
        voters = load_json_data(self.data_file)
        initial_count = len(voters)
        
        voters = [v for v in voters if v["voter_id"] != voter_id]
        
        if len(voters) == initial_count:
            return {"error": f"Voter with ID {voter_id} not found."}
        
        save_json_data(self.data_file, voters)
        return {"success": f"Voter with ID {voter_id} deleted successfully."}
    
    def list_all_voters(self) -> dict:
        voters = load_json_data(self.data_file)
        if not voters:
            return {"error": "No voters registered yet."}
        return {"voters": voters}
