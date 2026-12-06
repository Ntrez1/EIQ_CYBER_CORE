#!/usr/bin/env python3
"""NEUROX — Neural Net + Q-Learning + Chatbot (Termux CLI)"""
import random, math, os, sys, time

# ─────────────────────────────────────────
# 1. NEURAL NETWORK (backprop manual)
# ─────────────────────────────────────────
class NeuralNet:
    def __init__(self, nin, nhid, nout, lr=0.5):
        self.W1 = [[random.uniform(-1,1) for _ in range(nhid)] for _ in range(nin)]
        self.b1 = [0.0]*nhid
        self.W2 = [[random.uniform(-1,1) for _ in range(nout)] for _ in range(nhid)]
        self.b2 = [0.0]*nout
        self.lr = lr

    @staticmethod
    def sig(x): return 1/(1+math.exp(-x))
    @staticmethod
    def sigD(y): return y*(1-y)

    def forward(self, x):
        self.h = [self.sig(self.b1[j] + sum(x[i]*self.W1[i][j] for i in range(len(x))))
                  for j in range(len(self.b1))]
        self.o = [self.sig(self.b2[k] + sum(self.h[j]*self.W2[j][k] for j in range(len(self.h))))
                  for k in range(len(self.b2))]
        return self.o

    def train(self, x, target):
        out = self.forward(x)
        dOut = [(out[k]-target[k])*self.sigD(out[k]) for k in range(len(out))]
        dHid = [sum(dOut[k]*self.W2[j][k] for k in range(len(dOut)))*self.sigD(self.h[j])
                for j in range(len(self.h))]
        for j in range(len(self.h)):
            for k in range(len(self.o)):
                self.W2[j][k] -= self.lr*dOut[k]*self.h[j]
        for k in range(len(self.b2)):
            self.b2[k] -= self.lr*dOut[k]
        for i in range(len(x)):
            for j in range(len(self.h)):
                self.W1[i][j] -= self.lr*dHid[j]*x[i]
        for j in range(len(self.b1)):
            self.b1[j] -= self.lr*dHid[j]
        return sum((out[k]-target[k])**2 for k in range(len(out)))/len(out)

XOR = [([0,0],[0]),([0,1],[1]),([1,0],[1]),([1,1],[0])]

def menu_xor():
    nn = NeuralNet(2,4,1)
    print("\n[NEURAL NET] Latih 5000 epoch...")
    loss = 0
    for e in range(5000):
        loss = 0
        random.shuffle(XOR)
        for x,y in XOR: loss += nn.train(x,y)
        loss /= len(XOR)
        if e % 1000 == 0:
            print(f"  epoch {e:4d} | loss {loss:.5f}")
    print(f"  final loss: {loss:.5f}\n")
    for x,y in XOR:
        p = nn.forward(x)[0]
        print(f"  {x} → {p:.3f} ({'1' if p>0.5 else '0'})  target={y[0]}")
    input("\nEnter untuk kembali...")

# ─────────────────────────────────────────
# 2. Q-LEARNING (grid 8x8)
# ─────────────────────────────────────────
GW = 8
START = (0,0)
GOAL = (7,7)
WALLS = {(2,2),(2,3),(2,4),(5,1),(5,2),(5,3),(5,4),(5,5)}
ACTS = [(-1,0),(1,0),(0,-1),(0,1)]
ARROWS = ['↑','↓','←','→']

def inb(r,c): return 0<=r<GW and 0<=c<GW and (r,c) not in WALLS

def train_rl(episodes=2000):
    Q = {}
    for _ in range(episodes):
        r,c = START
        for _ in range(200):
            if (r,c) not in Q: Q[(r,c)] = [0.0]*4
            q = Q[(r,c)]
            a = random.randrange(4) if random.random()<0.2 else q.index(max(q))
            nr,nc = r+ACTS[a][0], c+ACTS[a][1]
            if not inb(nr,nc): nr,nc = r,c
            done = (nr,nc)==GOAL
            reward = 1 if done else -0.01
            if (nr,nc) not in Q: Q[(nr,nc)] = [0.0]*4
            nq = Q[(nr,nc)]
            target = reward if done else reward + 0.95*max(nq)
            q[a] += 0.1*(target - q[a])
            r,c = nr,nc
            if done: break
    return Q

def show_grid(Q, pos, trail):
    os.system('clear')
    print("NEUROX — Q-Learning Agent\n")
    for r in range(GW):
        row = ""
        for c in range(GW):
            if (r,c) in WALLS: row += " ## "
            elif (r,c)==GOAL: row += " ★  "
            elif (r,c)==pos: row += " A  "
            elif (r,c) in trail: row += " ·  "
            else: row += "    "
        print(row)
    print()

def menu_rl():
    print("\n[Q-LEARNING] Latih 2000 episode...")
    Q = train_rl(2000)
    print(f"  Q-states: {len(Q)}")
    print("\nJalankan agent? (y/n): ", end="")
    if input().strip().lower() != 'y':
        return
    r,c = START
    trail = set()
    for step in range(300):
        show_grid(Q, (r,c), trail)
        if (r,c)==GOAL:
            print(f"✅ Sampai tujuan dalam {step} langkah!")
            break
        q = Q.get((r,c), [0]*4)
        a = q.index(max(q))
        nr,nc = r+ACTS[a][0], c+ACTS[a][1]
        if not inb(nr,nc): nr,nc = r,c
        trail.add((r,c))
        r,c = nr,nc
        time.sleep(0.3)
    else:
        print("⚠️ Agent tersesat.")
    input("\nEnter untuk kembali...")

# ─────────────────────────────────────────
# 3. CHATBOT
# ─────────────────────────────────────────
import re

def hitung(a,b,op):
    if op=='+': return a+b
    if op=='-': return a-b
    if op=='*': return a*b
    if op=='/': return '∞' if b==0 else a/b

def jawab(text):
    t = text.lower()
    if re.search(r'\b(halo|hai|hi)\b', t): return "Halo! Aku NEUROX."
    if 'siapa kamu' in t: return "Aku NEUROX, AI lokal di Termux."
    if 'apa itu ai' in t: return "AI = program yang belajar dari data."
    m = re.search(r'(?:berapa|matematika)\s*(-?\d+)\s*([+\-*/])\s*(-?\d+)', t)
    if m: return f"{m[1]} {m[2]} {m[3]} = {hitung(int(m[1]),int(m[3]),m[2])}"
    if re.search(r'(makasih|thanks|terima kasih)', t): return "Sama-sama 🙏"
    return "Belum paham. Coba 'halo', 'berapa 12*7', 'siapa kamu'."

def menu_chat():
    print("\n[CHATBOT] Ketik pesan ('exit' untuk keluar)\n")
    while True:
        try: msg = input("Kamu: ").strip()
        except (EOFError, KeyboardInterrupt): break
        if msg.lower() in ('exit','quit'): break
        if not msg: continue
        print("NEUROX:", jawab(msg))

# ─────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────
def main():
    while True:
        os.system('clear')
        print("""
╔══════════════════════════════╗
║        NEUROX  CLI           ║
╠══════════════════════════════╣
║  1. Neural Net (XOR)         ║
║  2. Q-Learning (Grid)        ║
║  3. Chatbot                  ║
║  0. Keluar                   ║
╚══════════════════════════════╝
""")
        p = input("Pilih: ").strip()
        if p=='1': menu_xor()
        elif p=='2': menu_rl()
        elif p=='3': menu_chat()
        elif p=='0': print("Sampai jumpa!"); break

if __name__ == "__main__":
    main()
