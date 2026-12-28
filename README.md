# Network-Intrusion-Detection
Machine learning Network Intrusion Detection System on UNSW-NB15 using a Random Forest pipeline (99% attack recall, 87% accuracy) with a live Gradio demo.
 Project Overview
Cyber attacks hide inside normal network traffic. I built an Intrusion Detection System that classifies each network flow as Normal or Attack, and I turned it into a live demo with Gradio. 🔐

🎯 Problem Statement
Security teams can't inspect millions of connections by hand. The goal was to detect attacks automatically, and to catch as many of them as possible.

🛠️ Tech Stack
Python 🐍 | Pandas | NumPy | Scikit-learn (Pipeline + Random Forest) | Matplotlib / Seaborn | Gradio | Google Colab ☁️

⚙️ How It Works
1️⃣ Loaded the UNSW-NB15 dataset: 175,341 training records, 82,332 test records, 42 features
2️⃣ Checked label balance (68.1% attack, 31.9% normal), missing values and duplicates
3️⃣ Separated features from labels, dropping id, attack_cat and label to avoid target leakage
4️⃣ Built a scikit-learn Pipeline: preprocessing + Random Forest (100 trees)
5️⃣ Evaluated with a confusion matrix and classification report
6️⃣ Analysed detection by attack type
7️⃣ Deployed an interactive Gradio demo to test traffic in real time

📊 Results
✅ 99% attack recall: 44,673 of 45,332 attacks caught
✅ 87% overall accuracy on 82,332 unseen records
✅ Near-perfect detection of most attack types: Reconnaissance (99.97%), DoS (99.90%), Exploits (99.61%), Shellcode (99.47%), and 100% on Backdoor, Analysis, Generic and Worms
⚠️ Hardest category: Fuzzers (about 90%)
⚖️ Trade-off: some normal traffic gets flagged as an attack (normal-class recall 73%), so false alarms are the main thing to improve
