import hashlib
import time
import json

class Block:
    def __init__(self, index, vote_data, previous_hash):
        self.index = index
        self.timestamp = time.time()
        self.vote_data = vote_data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()
        
    def calculate_hash(self):
        block_string = f"{self.index}{self.timestamp}{self.vote_data}{self.previous_hash}"
        return hashlib.sha256(block_string.encode()).hexdigest()

    def to_dict(self):
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "vote_data": self.vote_data,
            "previous_hash": self.previous_hash,
            "hash": self.hash
        }

class Blockchain:
    def __init__(self, candidate_name):
        self.chain = []
        self.candidate_name = candidate_name
        self.create_genesis_block()
        
    def create_genesis_block(self):
        genesis_block = Block(index=0, vote_data=f"Genesis Block: {self.candidate_name} Ledger Initialized", previous_hash="0")
        self.chain.append(genesis_block)
        
    def get_latest_block(self):
        return self.chain[-1]
        
    def add_block(self, vote_string):
        new_block = Block(
            index=len(self.chain),
            vote_data=vote_string,
            previous_hash=self.get_latest_block().hash
        )
        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]
            if current_block.hash != current_block.calculate_hash():
                return False
            if current_block.previous_hash != previous_block.hash:
                return False
        return True

class ElectionManager:
    def __init__(self, candidate_list):
        self.ballot_boxes = {candidate: Blockchain(candidate) for candidate in candidate_list}
        self.registered_voters = ["Voter_001", "Voter_002", "Voter_003", "Voter_004"]
        self.voted_voters = set()
        
    def cast_vote(self, voter_id, candidate):
        if voter_id not in self.registered_voters or voter_id in self.voted_voters or candidate not in self.ballot_boxes:
            print(f" REJECTED: Invalid transaction for {voter_id}.")
            return False
            
        self.voted_voters.add(voter_id)
        vote_string = f"Valid Vote cast by {voter_id}"
        self.ballot_boxes[candidate].add_block(vote_string)
        print(f" SUCCESS: {voter_id}'s vote secured in {candidate}'s ledger.")
        return True

    def save_election_results(self, filename="election_results.json"):
        formatted_data = {
            "voted_voters_log": list(self.voted_voters),
            "ballot_boxes": {}
        }
        
        for candidate, blockchain in self.ballot_boxes.items():
            formatted_data["ballot_boxes"][candidate] = [block.to_dict() for block in blockchain.chain]
            
        with open(filename, "w") as json_file:
            json.dump(formatted_data, json_file, indent=4)
        print(f"\n DATA PERSISTENCE: Election data permanently saved to '{filename}'!")

if __name__ == "__main__":
    election = ElectionManager(candidate_list=["Candidate_A", "Candidate_B"])
    
    print("--- Live Election Simulation ---")
    election.cast_vote("Voter_001", "Candidate_A")
    election.cast_vote("Voter_002", "Candidate_B")
    election.cast_vote("Voter_003", "Candidate_A")
    
    election.save_election_results()