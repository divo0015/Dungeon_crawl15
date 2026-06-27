import json
SCORES_FILE = "scored.json"

def calculate_score(player,turns_taken):
    return (
        player.xp * 10
        + player.gold * 5
        + player.level * 100
        - turns_taken * 2
    )
def save_scores(name,score):
    scores = load_scores()
    scores.append({"name":name, "score":score})
    scores = sorted(scores, key = lambda x:x["score"],reverse= True)
    scores = scores[:5]
    with open (SCORES_FILE,"w") as f:
        json.dump(scores,f,indent=2)
def load_scores():
    try: 
        with open(SCORES_FILE,"r") as f:
            return json.load(f)
    except FileNotFoundError:
        return[]

def show_leaderboard():
    scores = load_scores()
    if not scores:
        print(" No scores yet.")
        return 
    print("---top 5---")
    for i,s in enumerate(scores,1):
        print(f"  {i}. {s['name']:12} {s['score']}")