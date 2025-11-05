# Quick demo
1. Create a virtualenv and install requirements:
   ```
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Train dummy model:
   ```
   python3 train_model.py
   ```
3. Start listener (as root) and add iptables rule (in another terminal):
   ```
   sudo ./iptables_nfqueue.sh start
   sudo python3 poc_fw.py
   ```
4. Generate traffic to test (e.g., use curl to port 80, or nc to port 4444 to trigger PoC drop).
