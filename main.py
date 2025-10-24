import streamlit as st
from voter_manager import VoterManager
from candidate_manager import CandidateManager
from voting_system import VotingSystem
import json

# Function to display vote count for a candidate and save information
def display_vote_count():
    # Initialize voting system
    voting_system = VotingSystem()

    st.markdown('<h2 class="section-header">Vote Count for a Candidate</h2>', unsafe_allow_html=True)
    
    # Input for Candidate ID to count votes
    candidate_id = st.number_input("Enter Candidate ID to count votes:", min_value=1)
    
    # Button to trigger vote counting
    if st.button("Count Votes"):
        # Count the votes using the `count_votes` function
        vote_count = voting_system.count_votes(candidate_id)
        
        # Save the count to the JSON file
        count_data = {
            "candidate_id": candidate_id,
            "votes": vote_count
        }
        # Save the count info into a JSON file
        with open('vote_count.json', 'a') as f:
            json.dump(count_data, f, indent=2)
            f.write("\n")

        # Display the result
        st.success(f"Candidate ID {candidate_id} has received {vote_count} votes.")
        st.write(f"Total Votes for Candidate {candidate_id}: {vote_count}")
        st.json(count_data)  # Display the JSON response as well

def main():
    # Initialize managers
    voter_manager = VoterManager()
    candidate_manager = CandidateManager()
    voting_system = VotingSystem()

    # Page configuration
    st.set_page_config(
        page_title="Electoral Management System",
        page_icon="🗳️",
        layout="wide"
    )

    # Custom CSS for styling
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

    # Dashboard Section
    if section == "🏠 Dashboard":
        st.markdown('<h2 class="section-header">Dashboard</h2>', unsafe_allow_html=True)
        
        st.write("Welcome to the Electoral Management System Dashboard!")
        
        # Call the display_vote_count function
        display_vote_count()

    # Voter Management Section
    elif section == "👥 Voter Management":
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

    # Candidate Management Section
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

    # Voting Section
    elif section == "Cast Vote":
        st.markdown('<h2 class="section-header">Cast Your Vote</h2>', unsafe_allow_html=True)
    
        voter_id = st.number_input("Enter your Voter ID:", min_value=1)
        candidate_id = st.number_input("Enter Candidate ID to vote for:", min_value=1)
    
        # Button to cast the vote
        if st.button("Cast Vote"):
            result = voting_system.cast_vote(voter_id, candidate_id)
            if "error" in result:
                st.error(result["error"])
            else:
                st.success(f"Vote cast successfully! Vote ID: {result['vote_id']}")
                st.json(result)  # Display the vote information

if __name__ == "__main__":
    main()
