"""One-off: insert a 'viewer voice' question (open loop) after line 1 in scripts that had none."""
import glob, re
Q = {
 "002": "Five seconds? For a whole game?", "003": "So what happens if you stop pretending?",
 "009": "So should everyone watch?", "012": "Which three?", "013": "Then why put it on camera at all?",
 "016": "But which one is yours?", "017": "Why does nobody plan those?", "018": "Why not?",
 "019": "Then what's missing?", "021": "Then how do you win?", "023": "Then who makes the content?",
 "025": "So when is someday?", "026": "What if it goes wrong?", "030": "Wait — why the pauses?",
 "031": "Then what is?", "033": "Then what's the point?", "036": "What's on it?",
 "041": "Why record it on day one?", "042": "Then who designs them?", "043": "Only ten?",
 "044": "Isn't that how it always works?", "045": "So what kills them?", "046": "Then what is she?",
 "047": "Then how does she know you?", "048": "What does she say?", "050": "Why zero?",
 "052": "Why does that matter?", "053": "Why would anyone skip their own premiere?",
 "054": "Why does that matter?", "056": "Backwards how?", "057": "Then who does?",
 "059": "Which one would you pick?", "060": "So what's missing?", "063": "So what if you don't know anyone?",
 "065": "So how do you earn it?", "068": "Which one fits you?", "069": "What thing?",
 "070": "Says who?", "072": "So why aren't they buying?", "073": "Then what do they sell?",
 "074": "So why does nobody film it?", "075": "So what's the next level?", "076": "Then what is?",
 "077": "So what now?", "080": "Why say no to people who want to play?", "081": "Then why do it?",
 "082": "How can 'free' be expensive?", "086": "Then what actually works?", "087": "Boring? Really?",
 "088": "So who's right?", "091": "Wait — why?", "093": "So which is it?", "094": "Then who's behind them?",
 "097": "Wait, what?", "098": "Fair question. So how do you know?", "099": "Then when?",
}
for f in glob.glob("[A-H]-*.md"):
    out, cur, n = [], None, 0
    for line in open(f, encoding="utf-8"):
        m = re.match(r"## TGX-(\d{3}) ", line)
        if m:
            cur, n = m[1], 0
        if line.startswith("- ") and cur:
            n += 1
            out.append(line)
            if n == 1 and cur in Q:
                out.append(f'- {Q[cur]} || Viewer voice: open "?" loop\n')
            continue
        out.append(line)
    open(f, "w", encoding="utf-8").write("".join(out))
print(len(Q), "questions")
