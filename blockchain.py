import hashlib
import json
from time import time

class Blockchain:
    def __init__(self):
        self.chain = []
        self.pending_votes = []
        
        # Create the Genesis Block (The first block in the chain)
        self.new_block(previous_hash='1', proof=100)

    def new_block(self, proof, previous_hash=None):
        """
        Create a new block in the Blockchain
        :param proof: The proof given by the Proof of Authority algorithm
        :param previous_hash: Hash of previous block
        :return: New Block
        """
        block = {
            'index': len(self.chain) + 1,
            'timestamp': time(),
            'votes': self.pending_votes,
            'proof': proof,
            'previous_hash': previous_hash or self.hash(self.chain[-1]),
        }
        
        # Reset the current list of votes
        self.pending_votes = []
        
        self.chain.append(block)
        return block

    def new_vote(self, voter_id, candidate_id):
        """
        Creates a new vote to go into the next mined Block
        """
        self.pending_votes.append({
            'voter_id': voter_id,
            'candidate': candidate_id,
            'timestamp': time()
        })
        return self.last_block['index'] + 1

    @staticmethod
    def hash(block):
        """
        Creates a SHA-256 hash of a Block
        """
        # We must make sure the Dictionary is Ordered, or we'll have inconsistent hashes
        block_string = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

    @property
    def last_block(self):
        return self.chain[-1]

    def proof_of_authority(self):
        """
        A lightweight proof mechanism. 
        In a real CPU-mining system, this would loop 10M times.
        Here, we just return a simple confirmation token.
        """
        return "AUTHORIZED_BY_SERVER_CPU"