import json
import sha256

def is_block_fine(block_hash, required_length):
    length = 0
    for chr in block_hash:
        if (chr == '0'):
            length+=1
        if length == required_length:
            return True
        if (chr != '0'):
            return False

if __name__ == "__main__":
    block_json = '{"data": "data", "nonce": "0"}' # maybe replace with real block
    block = json.loads(block_json)
    hash = ""
    my_sha = sha256.SHA256()
    while True:
        hash = my_sha.hash(my_sha.hash(block['data'] + block['nonce']))
        if is_block_fine(hash, 4):
            break
        block['nonce'] = str(int(block['nonce']) + 1)
    print(f"Block nonce {block['nonce']}")
    print(f'Block hash: {hash}')