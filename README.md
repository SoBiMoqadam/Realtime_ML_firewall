# Real‑Time ML Firewall (PoC)

> A lightweight proof‑of‑concept real‑time firewall that combines kernel packet hooking with a small machine‑learning inference pipeline to detect and act on suspicious traffic.

---

## Disclaimer
This project is an **educational** proof of concept. It is not production hardened. Running the listener requires root privileges and installation of system packages (e.g. `libnetfilter‑queue-dev`). Do **not** deploy this on production hosts without a security review. Be mindful of privacy and legal implications before logging or inspecting real payloads.

---

## What’s included

- `poc_fw.py` — NFQUEUE listener using **NetfilterQueue** + **Scapy** that performs real‑time packet inspection and applies a simple ML decision. 
- `train_model.py` — script that generates a tiny synthetic dataset and trains a sample **RandomForest** model saved as `model.pkl`.
- `model.pkl` — the trained sample model (small, for demo purposes).
- `iptables_nfqueue.sh` — helper script to route incoming packets into NFQUEUE for the PoC.
- `api.py` — minimal **FastAPI** management endpoint (health and model info), useful for extensions.
- `Dockerfile`, `requirements.txt`, `DEMO.md`, `README.md`, `CONTRIBUTING.md`, `LICENSE`, `.gitignore`.

---

## Features

- Real‑time packet interception using NFQUEUE.
- Lightweight feature extraction per packet (length, protocol, ports, TCP flags).
- ML inference hook to accept/drop packets dynamically (sample thresholding included).
- Trainable offline pipeline (use `train_model.py` to create/update `model.pkl`).
- Simple management API scaffold (FastAPI) for health checks and future controls.

---

## Architecture (high level)

1. **Kernel hook** — iptables rule sends packets to NFQUEUE.
2. **User‑space listener** (`poc_fw.py`) — receives packets, extracts features and performs inference.
3. **Decision** — `ACCEPT`, `DROP` (or `MARK`) based on model score and policy.
4. **Optional logging & metrics** — extend to Elastic/Prometheus/Grafana for observability.

---

## Quickstart (Linux)

> These steps assume a Debian/Ubuntu environment and that you have root or sudo access.

1. Create a virtual environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Install system packages required by NetfilterQueue:

```bash
sudo apt update
sudo apt install -y libnetfilter-queue-dev build-essential
```

3. Train the demo model (creates `model.pkl`):

```bash
python3 train_model.py
```

4. Start the NFQUEUE rule and listener (two terminals):

Terminal A (insert rule):

```bash
sudo ./iptables_nfqueue.sh start
```

Terminal B (start listener as root):

```bash
sudo python3 poc_fw.py
```

5. Test behavior: generate traffic to a port that triggers the demo rule (e.g. `nc -zv localhost 4444`) and observe the listener logs.

6. When finished, remove the iptables rule:

```bash
sudo ./iptables_nfqueue.sh stop
```

---

## Recommended next steps (to make the project production‑worthy)

- Move from per‑packet to flow‑level aggregation (sliding window features) to reduce false positives.
- Add whitelisting, rate‑limit based blocking, and manual overrides.
- Replace NetfilterQueue if high throughput required — consider **eBPF/XDP** for kernel‑level processing.
- Add secure log redaction and storage (don’t persist raw payloads without consent).
- Instrument metrics (Prometheus) and dashboard (Grafana / React UI).
- Harden packaging (systemd unit, container security, capability drops) and add tests.

---

## How to update your local repo with this README

If you replaced or updated your `README.md` file with this content locally, run:

```bash
git add README.md
git commit -m "chore: improve README and docs"
git push origin main
```

If `origin` is not configured or you need to update it:

```bash
git remote remove origin
git remote add origin https://github.com/<your-user>/<your-repo>.git
git branch -M main
git push -u origin main
```

> If GitHub prompts for credentials during `git push`, use a Personal Access Token (PAT) in place of your password.

---

## Contributing

Feel free to open issues or PRs. Good first contributions:

- Flow‑aggregation logic and flow state management
- Integration tests using `tcpreplay` or synthetic traffic generators
- eBPF or nftables alternative implementation
- Basic React/Grafana frontend for alerts and logs

---

## License

This project is provided under the MIT License — see `LICENSE` for details.

---

Thanks for checking out the PoC — reach out if you want a CI workflow, a simple frontend, or help migrating to eBPF.
