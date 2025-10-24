import streamlit as st
import os
import json
from datetime import datetime

# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================

def load_json_data(filename: str) -> list:
    """Load data from JSON file, return empty list if file doesn't exist."""
    if not os.path.exists(filename):
        return []
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []

def save_json_data(filename: str, data: list) -> None:
    """Save data to JSON file."""
    with open(filename, "w") as file:
        json.dump(data, file, indent=2)

def get_next_id(id_file: str) -> int:
    """Get the next available ID from the ID tracking file."""
    if not os.path.exists(id_file):
        return 1
    
    try:
        with open(id_file, "r") as f:
            ids = [int(x.strip()) for x in f.readlines() if x.strip().isdigit()]
        return max(ids) + 1 if ids else 1
    except:
        return 1

def save_id(id_file: str, new_id: int) -> None:
    """Save a new ID to the tracking file."""
    with open(id_file, "a") as f:
        f.write(f"{new_id}\n")

# =============================================================================
# VOTER MANAGEMENT MODULE
# =============================================================================

class VoterManager:
    def __init__(self):
        self.data_file = "voter_data.json"
        self.id_file = "voter_ids.txt"
    
    def register_voter(self, name: str, age: int) -> dict:
        """Register a new voter."""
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
        """Get voter information by ID."""
        voters = load_json_data(self.data_file)
        voter = next((v for v in voters if v["voter_id"] == voter_id), None)
        
        if voter:
            return voter
        return {"error": f"Voter with ID {voter_id} was not found."}
    
    def update_voter(self, voter_id: int, name: str, age: int) -> dict:
        """Update voter information."""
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
        """Delete a voter by ID."""
        voters = load_json_data(self.data_file)
        initial_count = len(voters)
        
        voters = [v for v in voters if v["voter_id"] != voter_id]
        
        if len(voters) == initial_count:
            return {"error": f"Voter with ID {voter_id} not found."}
        
        save_json_data(self.data_file, voters)
        return {"success": f"Voter with ID {voter_id} deleted successfully."}
    
    def list_all_voters(self) -> dict:
        """List all registered voters."""
        voters = load_json_data(self.data_file)
        if not voters:
            return {"error": "No voters registered yet."}
        return {"voters": voters}


# =============================================================================
# CANDIDATE MANAGEMENT MODULE
# =============================================================================

class CandidateManager:
    def __init__(self):
        self.data_file = "candidates_data.json"
        self.id_file = "candidate_ids.txt"
    
    def register_candidate(self, name: str, party: str) -> dict:
        """Register a new candidate."""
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
        """Get candidate information by ID."""
        candidates = load_json_data(self.data_file)
        candidate = next((c for c in candidates if c["candidate_id"] == candidate_id), None)
        
        if candidate:
            return candidate
        return {"error": f"Candidate with ID {candidate_id} was not found."}
    
    def list_all_candidates(self) -> dict:
        """List all registered candidates."""
        candidates = load_json_data(self.data_file)
        if not candidates:
            return {"error": "No candidates registered yet."}
        return {"candidates": candidates}
    
    def update_candidate(self, candidate_id: int, name: str, party: str) -> dict:
        """Update candidate information."""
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
        """Delete a candidate by ID."""
        candidates = load_json_data(self.data_file)
        initial_count = len(candidates)
        
        candidates = [c for c in candidates if c["candidate_id"] != candidate_id]
        
        if len(candidates) == initial_count:
            return {"error": f"Candidate with ID {candidate_id} not found."}
        
        save_json_data(self.data_file, candidates)
        return {"success": f"Candidate with ID {candidate_id} deleted successfully."}



class VotingSystem:
    def __init__(self):
        self.votes_data_file = "votes_data.json"
        self.voter_data_file = "voter_data.json"
        self.candidate_data_file = "candidates_data.json"
    
    def cast_vote(self, voter_id: int, candidate_id: int) -> dict:
        """Cast a vote for a candidate with validation to prevent duplicate voting."""
        
        # Check if voter has already voted
        if self.has_voted(voter_id):
            return {"error": "Voter has already voted."}
        
        # Validate voter exists
        if not self.voter_exists(voter_id):
            return {"error": f"Voter with ID {voter_id} does not exist."}
        
        # Validate candidate exists
        if not self.candidate_exists(candidate_id):
            return {"error": f"Candidate with ID {candidate_id} does not exist."}
        
        # Create a unique vote ID
        vote_id = self.get_next_vote_id()
        
        # Record the vote
        vote_data = {
            "vote_id": vote_id,
            "voter_id": voter_id,
            "candidate_id": candidate_id,
            "timestamp": datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ")
        }
        
        # Append the vote to the votes data file
        votes = self.load_json_data(self.votes_data_file)
        votes.append(vote_data)
        self.save_json_data(self.votes_data_file, votes)
        
        # Mark the voter as having voted (update their `has_voted` status)
        self.update_voter_vote_status(voter_id)
        
        return {
            "vote_id": vote_id,
            "voter_id": voter_id,
            "candidate_id": candidate_id,
            "timestamp": vote_data["timestamp"]
        }

    def has_voted(self, voter_id: int) -> bool:
        """Check if the voter has already voted."""
        votes = self.load_json_data(self.votes_data_file)
        return any(vote["voter_id"] == voter_id for vote in votes)

    def voter_exists(self, voter_id: int) -> bool:
        """Check if a voter exists in the voter data."""
        voters = self.load_json_data(self.voter_data_file)
        return any(voter["voter_id"] == voter_id for voter in voters)
    
    def candidate_exists(self, candidate_id: int) -> bool:
        """Check if a candidate exists in the candidate data."""
        candidates = self.load_json_data(self.candidate_data_file)
        return any(candidate["candidate_id"] == candidate_id for candidate in candidates)

    def get_next_vote_id(self) -> int:
        """Get the next available vote ID."""
        if not os.path.exists(self.votes_data_file):
            return 1
        votes = self.load_json_data(self.votes_data_file)
        return max([vote["vote_id"] for vote in votes], default=0) + 1

    def load_json_data(self, filename: str) -> list:
        """Load data from JSON file."""
        if not os.path.exists(filename):
            return []
        with open(filename, "r") as file:
            return json.load(file)

    def save_json_data(self, filename: str, data: list) -> None:
        """Save data to JSON file."""
        with open(filename, "w") as file:
            json.dump(data, file, indent=2)

    def update_voter_vote_status(self, voter_id: int) -> None:
        """Update a voter's `has_voted` status to True after they vote."""
        voters = self.load_json_data(self.voter_data_file)
        for voter in voters:
            if voter["voter_id"] == voter_id:
                voter["has_voted"] = True
                break
        self.save_json_data(self.voter_data_file, voters)

# =============================================================================
# STREAMLIT UI
# =============================================================================

def main():
    # Initialize managers
    voter_manager = VoterManager()
    candidate_manager = CandidateManager()
   
    
    # Page configuration
    st.set_page_config(
        page_title="Electoral Management System",
        page_icon="🗳️",
        layout="wide"
    )
    
    # Custom CSS for better styling
    st.markdown(""" 
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
        border-bottom: 3px solid #1f77b4;
        padding-bottom: 1rem;
    }
    .section-header {
        color: #2e7d32;
        font-size: 1.5rem;
        margin: 1.5rem 0 1rem 0;
        border-left: 4px solid #2e7d32;
        padding-left: 1rem;
    }
    .stats-container {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .success-message {
        color: #2e7d32;
        background-color: #e8f5e8;
        padding: 0.5rem;
        border-radius: 0.25rem;
        border-left: 4px solid #2e7d32;
    }
    .error-message {
        color: #d32f2f;
        background-color: #fde8e8;
        padding: 0.5rem;
        border-radius: 0.25rem;
        border-left: 4px solid #d32f2f;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Main header
    st.markdown('<h1 class="main-header">🗳️ Electoral Management System</h1>', unsafe_allow_html=True)
    
    # Sidebar navigation
    st.sidebar.title("📋 Navigation")
    section = st.sidebar.radio(
        "Select a section:",
        ["🏠 Dashboard", "👥 Voter Management", "🎯 Candidate Management", "Cast Vote"]
    )
    
    # Voter Management
    if section == "👥 Voter Management":
        st.markdown('<h2 class="section-header">Voter Management</h2>', unsafe_allow_html=True)
        
        voter_action = st.selectbox(
            "Choose an action:",
            ["Register New Voter", "View Voter Info", "Update Voter Info", "Delete Voter", "List All Voters"]
        )
        
        if voter_action == "Register New Voter":
            with st.form("register_voter_form"):
                col1, col2 = st.columns(2)
                with col1:
                    name = st.text_input("Full Name:", placeholder="Enter voter's full name")
                with col2:
                    age = st.number_input("Age:", min_value=1, max_value=120, value=18)
                
                submitted = st.form_submit_button("Register Voter", use_container_width=True)
                
                if submitted:
                    result = voter_manager.register_voter(name, age)
                    if "error" in result:
                        st.error(result["error"])
                    else:
                        st.success(f"✅ Voter {result['name']} registered successfully with ID: {result['voter_id']}")
                        st.json(result)
        
        elif voter_action == "View Voter Info":
            voter_id = st.number_input("Enter Voter ID:", min_value=1, step=1)
            if st.button("Get Voter Info"):
                result = voter_manager.get_voter(voter_id)
                if "error" in result:
                    st.error(result["error"])
                else:
                    st.success("Voter found!")
                    st.json(result)
        
        elif voter_action == "Update Voter Info":
            with st.form("update_voter_form"):
                voter_id = st.number_input("Voter ID to Update:", min_value=1, step=1)
                col1, col2 = st.columns(2)
                with col1:
                    new_name = st.text_input("New Name:")
                with col2:
                    new_age = st.number_input("New Age:", min_value=18, value=18)
                
                submitted = st.form_submit_button("Update Voter")
                
                if submitted:
                    result = voter_manager.update_voter(voter_id, new_name, new_age)
                    if "error" in result:
                        st.error(result["error"])
                    else:
                        st.success(result["success"])
        
        elif voter_action == "Delete Voter":
            voter_id = st.number_input("Enter Voter ID to Delete:", min_value=1, step=1)
            if st.button("Delete Voter", type="secondary"):
                if st.button("Confirm Deletion", type="primary"):
                    result = voter_manager.delete_voter(voter_id)
                    if "error" in result:
                        st.error(result["error"])
                    else:
                        st.success(result["success"])
        
        elif voter_action == "List All Voters":
            result = voter_manager.list_all_voters()
            if "error" in result:
                st.warning(result["error"])
            else:
                st.success(f"Found {len(result['voters'])} registered voters")
                st.dataframe(result["voters"], use_container_width=True)

    # Candidate Management
    elif section == "🎯 Candidate Management":
        st.markdown('<h2 class="section-header">Candidate Management</h2>', unsafe_allow_html=True)
        
        candidate_action = st.selectbox(
            "Choose an action:",
            ["Register New Candidate", "View Candidate Info", "Update Candidate Info", "Delete Candidate", "List All Candidates"]
        )
        
        if candidate_action == "Register New Candidate":
            with st.form("register_candidate_form"):
                col1, col2 = st.columns(2)
                with col1:
                    name = st.text_input("Candidate Name:", placeholder="Enter candidate's full name")
                with col2:
                    party = st.text_input("Political Party:", placeholder="Enter party name")
                
                submitted = st.form_submit_button("Register Candidate", use_container_width=True)
                
                if submitted:
                    result = candidate_manager.register_candidate(name, party)
                    if "error" in result:
                        st.error(result["error"])
                    else:
                        st.success(f"✅ Candidate {result['name']} registered successfully with ID: {result['candidate_id']}")
                        st.json(result)
        
        elif candidate_action == "View Candidate Info":
            candidate_id = st.number_input("Enter Candidate ID:", min_value=1, step=1)
            if st.button("Get Candidate Info"):
                result = candidate_manager.get_candidate(candidate_id)
                if "error" in result:
                    st.error(result["error"])
                else:
                    st.success("Candidate found!")
                    st.json(result)
        
        elif candidate_action == "Update Candidate Info":
            with st.form("update_candidate_form"):
                candidate_id = st.number_input("Candidate ID to Update:", min_value=1, step=1)
                col1, col2 = st.columns(2)
                with col1:
                    new_name = st.text_input("New Name:")
                with col2:
                    new_party = st.text_input("New Party:")
                
                submitted = st.form_submit_button("Update Candidate")
                
                if submitted:
                    result = candidate_manager.update_candidate(candidate_id, new_name, new_party)
                    if "error" in result:
                        st.error(result["error"])
                    else:
                        st.success(result["success"])
        
        elif candidate_action == "Delete Candidate":
            candidate_id = st.number_input("Enter Candidate ID to Delete:", min_value=1, step=1)
            if st.button("Delete Candidate", type="secondary"):
                if st.button("Confirm Deletion", type="primary"):
                    result = candidate_manager.delete_candidate(candidate_id)
                    if "error" in result:
                        st.error(result["error"])
                    else:
                        st.success(result["success"])
        
        elif candidate_action == "List All Candidates":
            result = candidate_manager.list_all_candidates()
            if "error" in result:
                st.warning(result["error"])
            else:
                st.success(f"Found {len(result['candidates'])} registered candidates")
                st.dataframe(result["candidates"], use_container_width=True)




    elif section == "🗳️ Voting":
        st.markdown('<h2 class="section-header">Cast Your Vote</h2>', unsafe_allow_html=True)
    
    voter_id = st.number_input("Enter your Voter ID:", min_value=1)
    candidate_id = st.number_input("Enter Candidate ID to vote for:", min_value=1)
    
    # Button to cast the vote
    if st.button("Cast Vote"):
        # Check if the voter has already voted (using the has_voted function)
        votes = load_json_data("votes_data.json")
        if any(vote["voter_id"] == voter_id for vote in votes):
            st.error("Voter has already voted.")
        else:
            # If the voter has not voted yet, cast the vote
            vote_id = get_next_vote_id()  # Get a new unique vote ID
            timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ")  # Timestamp for the vote
            
            # Record the vote
            new_vote = {
                "vote_id": vote_id,
                "voter_id": voter_id,
                "candidate_id": candidate_id,
                "timestamp": timestamp
            }
            
            votes.append(new_vote)
            save_json_data("votes_data.json", votes)
            
            # Update the voter's status to 'has_voted' if necessary
            voters = load_json_data("voter_data.json")
            for voter in voters:
                if voter["voter_id"] == voter_id:
                    voter["has_voted"] = True
                    break
            save_json_data("voter_data.json", voters)
            
            st.success(f"Vote cast successfully! Vote ID: {vote_id}")
            st.json(new_vote)  # Display the vote information


if __name__ == "__main__":
    main()
