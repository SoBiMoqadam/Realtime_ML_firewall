
#!/usr/bin/env python3

from netfilterqueue import NetfilterQueue
from scapy.all import IP, TCP
import pickle, time, os, collections

MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")
try:
    clf = pickle.load(open(MODEL_PATH, "rb"))
    print("Loaded model:", clf)
except Exception:
    clf = None
    print("No model found, running rule-based PoC")

# simple flow state (by tuple src,dst,sport,dport,proto)
flow_state = {}

def extract_features(pkt_bytes):
    try:
        pkt = IP(pkt_bytes)
    except Exception:
        return None
    features = {}
    features['len'] = len(pkt_bytes)
    features['proto'] = pkt.proto
    features['src'] = pkt.src
    features['dst'] = pkt.dst
    if pkt.haslayer(TCP):
        t = pkt[TCP]
        features['sport'] = t.sport
        features['dport'] = t.dport
        flags = int(t.flags)
        features['flags'] = flags
    else:
        features['sport'] = 0
        features['dport'] = 0
        features['flags'] = 0
    return features

def features_to_vector(f):
    return [f.get('len',0), f.get('proto',0), f.get('sport',0), f.get('dport',0), f.get('flags',0)]

def handle_packet(nfq_pkt):
    pkt_bytes = nfq_pkt.get_payload()
    feats = extract_features(pkt_bytes)
    if feats is None:
        nfq_pkt.accept()
        return
    vec = features_to_vector(feats)

    decision = "ACCEPT"
    if clf is not None:
        try:
            score = clf.predict_proba([vec])[0][1]
            if score > 0.7:
                decision = "DROP"
        except Exception as e:
            print("Model error:", e)
    else:
        # PoC rule: drop traffic to dport 4444
        if feats.get('dport') == 4444:
            decision = "DROP"

    if decision == "DROP":
        nfq_pkt.drop()
        print(f"[{time.strftime('%X')}] DROPPED {feats['src']}:{feats['sport']} -> {feats['dst']}:{feats['dport']} len={feats['len']}")
    else:
        nfq_pkt.accept()

if __name__ == "__main__":
    nfqueue = NetfilterQueue()
    nfqueue.bind(1, handle_packet)
    try:
        print("Starting NFQueue listener (queue 1). Run this as root.")
        nfqueue.run()
    except KeyboardInterrupt:
        print("Stopping")
    finally:
        nfqueue.unbind()
