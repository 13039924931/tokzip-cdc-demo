import hashlib

# Content-defined chunking: cut at rolling-hash boundaries.
def cdc_chunks(data, min_size=32, max_size=128, mask=0x3f):
    chunks = []
    start = 0
    h = 0
    for i, byte in enumerate(data):
        h = ((h << 5) ^ byte) & 0xffffffff
        size = i - start + 1
        if size >= max_size or (size >= min_size and (h & mask) == 0):
            chunks.append(data[start:i + 1])
            start = i + 1
    if start < len(data):
        chunks.append(data[start:])
    return chunks

# Simulate multiple AI coding-agent requests with repeated context.
def simulate(requests):
    seen = set()
    total = 0
    uploaded = 0
    sent = 0
    for req in requests:
        raw = req.encode()
        total += len(raw)
        for chunk in cdc_chunks(raw):
            digest = hashlib.sha256(chunk).hexdigest()
            if digest not in seen:
                seen.add(digest)
                uploaded += len(chunk)
                sent += 1
    return total, uploaded, sent, len(seen)

def build_requests(count=20):
    system = 'You are a coding agent. Follow repo conventions. ' * 10
    snippet = 'def add(a,b): return a+b. ' * 30
    requests = []
    for i in range(count):
        task = '# task ' + str(i) + ' print(add(' + str(i) + ',' + str(i + 1) + '))'
        requests.append(system + snippet + task)
    return requests

def main():
    requests = build_requests()
    total, uploaded, sent, unique = simulate(requests)
    saved = 100 * (1 - uploaded / total)
    print('total context bytes:', total)
    print('uploaded after dedup:', uploaded)
    print('unique chunks:', unique)
    print('new chunks sent:', sent)
    print('WAN upload saved: {:.2f}%'.format(saved))

if __name__ == '__main__':
    main()
