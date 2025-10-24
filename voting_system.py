# voting_system.py
import os
import json
from datetime import datetime
from utils import load_json_data, save_json_data, get_next_id

class VotingSystem:
    def __init__(self):
        self.votes_data_file = "votes_data.json"
        self.voter_data_file = "voter_data.json"
        self.candidate_data_file = "candidates_data.json"
    
    def cast_vote(self, voter_id: int, candidate_id: int) -> dict:
        if self.has_voted(voter_id):
            return {"error": "Voter has already voted."}
        
        if not self.voter_exists(voter_id):
            return {"error": f"Voter with ID {voter_id} does not exist."}
        
        if not self.candidate_exists(candidate_id):
            return {"error": f"Candidate with ID {candidate_id} does not exist."}
        
        vote_id = self.get_next_vote_id()
        vote_data = {
            "vote_id": vote_id,
            "voter_id": voter_id,
            "candidate_id": candidate_id,
            "timestamp": datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ")
        }
        
        votes = load_json_data(self.votes_data_file)
        votes.append(vote_data)
        save_json_data(self.votes_data_file, votes)
        
        self.update_voter_vote_status(voter_id)
        
        return {
            "vote_id": vote_id,
            "voter_id": voter_id,
            "candidate_id": candidate_id,
            "timestamp": vote_data["timestamp"]
        }
    def count_votes(self, candidate_id: int) -> int:
        """Count the total votes for a specific candidate."""
        votes = load_json_data(self.votes_data_file)
        return sum(1 for vote in votes if vote["candidate_id"] == candidate_id)

    def has_voted(self, voter_id: int) -> bool:
        votes = load_json_data(self.votes_data_file)
        return any(vote["voter_id"] == voter_id for vote in votes)

    def voter_exists(self, voter_id: int) -> bool:
        voters = load_json_data(self.voter_data_file)
        return any(voter["voter_id"] == voter_id for voter in voters)
    
    def candidate_exists(self, candidate_id: int) -> bool:
        candidates = load_json_data(self.candidate_data_file)
        return any(candidate["candidate_id"] == candidate_id for candidate in candidates)

    def get_next_vote_id(self) -> int:
        if not os.path.exists(self.votes_data_file):
            return 1
        votes = load_json_data(self.votes_data_file)
        return max([vote["vote_id"] for vote in votes], default=0) + 1

    def update_voter_vote_status(self, voter_id: int) -> None:
        voters = load_json_data(self.voter_data_file)
        for voter in voters:
            if voter["voter_id"] == voter_id:
                voter["has_voted"] = True
                break
        save_json_data(self.voter_data_file, voters)

    def filter_candidates_by_party(self, party_name: str) -> dict:
        """Filter candidates by their party affiliation."""
        candidates = load_json_data(self.candidate_data_file)
        filtered_candidates = [c for c in candidates if c["party"].lower() == party_name.lower()]
        return {"candidates": filtered_candidates}

    def get_leaderboard(self) -> dict:
        """Get voting results sorted by votes."""
        candidates = load_json_data(self.candidate_data_file)
        # Count the votes for each candidate
        candidate_votes = []
        for candidate in candidates:
            vote_count = self.count_votes(candidate["candidate_id"])
            candidate_votes.append({
                "candidate_id": candidate["candidate_id"],
                "name": candidate["name"],
                "votes": vote_count
            })
        # Sort the candidates by vote count in descending order
        sorted_results = sorted(candidate_votes, key=lambda x: x["votes"], reverse=True)
        return {"results": sorted_results}
